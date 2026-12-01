# ################################################
# Variables and aliases
# ################################################
alias typecheck := ty
alias types := ty

default:
    just --list

# ################################################
# Recipes
# ################################################
uv-sync:
    uv sync --all-groups --all-packages

uv-check-updates:
    uv tree --outdated --exclude-newer "3 days" --all-groups --depth 1 \
        --exclude-newer-package csm-fastapi-commons=false

dev port="8080":
    gcloud auth login
    uvicorn csm_models_gateway.main:app --host 0.0.0.0 --port "{{ port }}" --no-server-header --no-access-log --reload --reload-dir src

format:
    treefmt

fix:
    ruff check --fix --force-exclude .

ty path="$PWD":
    ty check --force-exclude {{ path }}

# Deletes the content of all interviewer/ folders below root. Destructive, use `export` instead.
remove-interviewer root=".":
    find {{ root }}/exercises -type d -name interviewer -exec find {} -mindepth 1 -delete \;

# Zip of the committed state without interviewer material, written to ./code-interview.zip
export:
    #!/usr/bin/env bash
    set -euo pipefail
    tmp="$(mktemp -d "${TMPDIR:-/tmp}/code-interview-export.XXXXXX")"
    trap 'rm -rf "$tmp"' EXIT
    git archive HEAD --prefix=code-interview/ | tar -x -C "$tmp"
    just remove-interviewer "$tmp/code-interview"
    rm -f code-interview.zip
    (cd "$tmp" && zip -qrD "{{ justfile_directory() }}/code-interview.zip" code-interview)
    echo "Wrote {{ justfile_directory() }}/code-interview.zip"

# Internal recipe to run all pre-commit logic
pre-commit-hooks:
    @echo "Running pre-commit hooks..."
    lefthook run pre-commit

commit: pre-commit-hooks
    cz commit -- --no-verify
