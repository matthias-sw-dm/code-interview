# Code Interview

## Exercises

The following coding exercises are available:

1. `01_architecture`: Architecture understanding and system engineering, understanding of technologies
1. `02_fastapi_refactoring`: Refactoring of monolithic FastAPI application
1. `03_fastapi_feature`: New feature in FastAPI application
1. `04_data_engineering`: ETL pipelines and data engineering
1. `05_infrastructure`: Infrastructure as Code
1. `06_java_backend`: Java Backend ?
1. `07_react_frontend`: React frontend for a todo app against a mock REST API
1. `08_ml_classification`: Route support tickets to teams (text classification)
1. `09_fastapi_review`: Code review of a FastAPI service
1. `10_mr_reviews`: Review of a GitLab CI merge request

Interviewer notes, solutions and evaluation hints live in the `interviewer/` folder of each exercise and must never be given to a candidate.

## Requirements / Tooling

- Python 3.14 + uv
- Docker w/ postgres image downloaded
- Docker compose
- Java + SpringBoot + gradle
- nvm + pnpm
- tofu

## .zip export for interviewee

To create an export with all exercises and without interviewer notes (candidate material only) run:

```bash
just export
```

This writes `code-interview.zip` next to the `Justfile`. It is built from the committed state (`git archive HEAD`) in a temporary copy, so uncommitted changes are not included and your working tree is left untouched.
