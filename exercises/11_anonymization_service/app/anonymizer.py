"""Text anonymization with spaCy. Provided, you don't have to change it (but you may).

Good enough, not perfect: it finds names, organisations, places, dates, e-mail addresses and phone numbers.

Things you should know before you build an API around it:
- Creating an `Anonymizer` loads the spaCy model. That takes about a second, do it once.
- `anonymize` is plain blocking CPU work.
- Texts over `MAX_CHARS` raise `TextTooLongError` (spaCy needs lots of memory for huge inputs).
"""

import re
from dataclasses import dataclass

import spacy

MAX_CHARS = 100_000

# spaCy entity labels we replace, mapped to the placeholder we write
SPACY_LABELS = {"PERSON": "PERSON", "ORG": "ORG", "GPE": "LOCATION", "LOC": "LOCATION", "DATE": "DATE"}

_EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
_PHONE = re.compile(r"\+?\d[\d\s/().-]{7,}\d")


class TextTooLongError(ValueError):
    pass


@dataclass(frozen=True)
class Entity:
    type: str  # PERSON, ORG, LOCATION, DATE, EMAIL, PHONE
    start: int  # character offsets in the ORIGINAL text
    end: int


@dataclass(frozen=True)
class AnonymizationResult:
    text: str  # original text with every entity replaced by `[TYPE]`
    entities: list[Entity]


class Anonymizer:
    def __init__(self, model: str = "en_core_web_sm") -> None:
        self._nlp = spacy.load(model, disable=["lemmatizer"])

    def anonymize(self, text: str) -> AnonymizationResult:
        if len(text) > MAX_CHARS:
            raise TextTooLongError(f"text has {len(text)} characters, maximum is {MAX_CHARS}")

        entities = [Entity("EMAIL", m.start(), m.end()) for m in _EMAIL.finditer(text)]
        entities += [Entity("PHONE", m.start(), m.end()) for m in _PHONE.finditer(text)]
        entities += [
            Entity(SPACY_LABELS[e.label_], e.start_char, e.end_char)
            for e in self._nlp(text).ents
            if e.label_ in SPACY_LABELS
        ]
        entities = _drop_overlaps(sorted(entities, key=lambda e: (e.start, -e.end)))

        parts: list[str] = []
        cursor = 0
        for e in entities:
            parts += [text[cursor : e.start], f"[{e.type}]"]
            cursor = e.end
        parts.append(text[cursor:])
        return AnonymizationResult("".join(parts), entities)


def _drop_overlaps(sorted_entities: list[Entity]) -> list[Entity]:
    kept: list[Entity] = []
    for e in sorted_entities:
        if not kept or e.start >= kept[-1].end:
            kept.append(e)
    return kept


if __name__ == "__main__":
    import sys

    sample = "Contact Barack Obama at obama@example.com or +49 30 1234567 in Berlin on 5 May 2024."
    result = Anonymizer().anonymize(" ".join(sys.argv[1:]) or sample)
    print(result.text)
    for entity in result.entities:
        print(f"  {entity.type:<8} {entity.start}-{entity.end}")
