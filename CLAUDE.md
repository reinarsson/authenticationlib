# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

**Run tests**
```bash
pytest
```

**Run a single test**
```bash
pytest -k "test_name"
```

**Run with coverage**
```bash
pytest --cov=src/authenticationlib --cov-fail-under=80
```

**Install as editable package (required by sudokuservice)**
```bash
pip install -e .
```

## Git workflow — mandatory for all agents

1. **Always start from the latest `main`:**
   ```bash
   git checkout main && git pull origin main
   ```
2. **Never commit directly to `main`.** Always create a feature branch from it:
   ```bash
   git checkout -b feat/your-feature-name
   ```
3. Do all work on that branch and commit changes there.
4. Before opening a PR, run `pytest --cov=src/authenticationlib --cov-fail-under=80`. Do not open a PR if coverage is below 80%.
5. Open a PR to merge into `main` using `gh pr create`.
6. After opening the PR, monitor its status with `gh pr checks`. If any checks fail or review comments are posted, fix the issues on the same branch, commit, and push. Repeat until all checks pass and comments are resolved.

## Architecture

A modular, framework-agnostic authentication library (`authenticationlib`) with pluggable repositories:

- **`AuthService`** — register, login, logout, refresh with token rotation
- **`User`, `TokenPair`** — Pydantic domain models
- **`UserRepository`, `TokenRepository`** — Protocol interfaces (implement for your own storage backend)
- **`JwtHandler`** — JWT creation and validation via python-jose
- **`PasswordHasher`** — bcrypt password hashing
- **`InMemoryUserRepository`, `InMemoryTokenRepository`** — built-in in-memory adapters

Installed as an editable package (`pip install -e .`) and consumed by `sudokuservice` as a dependency. When making changes here, re-install or verify `sudokuservice` tests still pass.

## Code Standards

- **Python 3.11+**, `from __future__ import annotations` in every file
- Type hints on all signatures; Google-style docstrings on all public methods
- Branch naming: `feat/`, `fix/`, `chore/`, `refactor/`; Conventional Commits format
