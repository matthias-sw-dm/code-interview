# Exercise 11 - Serve an Anonymization Model

You have 90 minutes, in two parts.

## Situation

Our data science team trained an anonymization model. It takes a text and replaces names, organisations, places, dates, e-mail addresses and phone numbers with placeholders:

```
"Contact Barack Obama at obama@example.com."  ->  "Contact [PERSON] at [EMAIL]."
```

It lives in `app/anonymizer.py` as a ready-to-use `Anonymizer` class.

## Part 1: Serve the model

Build a FastAPI service around the model so that other teams can use it. The skeleton already runs (`GET /health`), the rest is up to you.

Keep it small, but build it the way you would build it for real.

## Part 2: Anonymize our old data

We have a few million old texts that have to be anonymized with this model, and more will come. Add a batch endpoint to your service for this.

We have no data for you, make up what you need. Tell us what you assume.

## How we work

We expect you to walk us through what you are doing while you work. We will interrupt if we have questions. If something is unclear ask.

## Good to know

- `uv sync` installs everything, including the small English spaCy model. No database, no docker.
- You can use any libraries you want and any tooling you normally use.
- The model is good enough, it does not need to be perfect. You don't have to understand how spaCy works, read the docstring at the top of `app/anonymizer.py`.
- Try the model from the command line: `uv run python -m app.anonymizer "Contact Barack Obama at obama@example.com."`
- Several teams will call the service.
- The texts contain personal data.

If you are done early, we will pick something from your list of things you would do next.

## What we look at

- REST API design (request and response shape, status codes, errors)
- How you handle a slow, blocking component inside an async service
- How you structure the code and where you set boundaries
- How you think about volume: what happens with a few million texts
- Handling of sensitive data
- Testing
- How you decide and how you explain those decisions
