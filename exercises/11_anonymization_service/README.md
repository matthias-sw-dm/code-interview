# 11 - Anonymization Service

## Scope

A skeleton FastAPI application around a spaCy based anonymizer.

- `app/anonymizer.py` — `Anonymizer` class, provided. Loads `en_core_web_sm` once on creation, `anonymize(text)` is blocking
- `app/main.py` — `create_app()` factory with middleware
- `app/middleware/logging.py` — Request/response logging middleware
- `app/routes/health.py` — `GET /health` (already working)
- `tests/` — pytest setup with a `client` fixture that starts a fresh app, and a placeholder test

## Running the App

```bash
uv sync
uv run uvicorn app.main:app --reload
curl http://localhost:8000/health
# {"status":"ok"}
```

API docs: http://localhost:8000/docs

## Try the anonymizer

```bash
uv run python -m app.anonymizer "Contact Barack Obama at obama@example.com."
```

## Tests

```bash
uv run pytest
```
