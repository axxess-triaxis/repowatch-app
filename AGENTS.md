# AGENTS.md

Guidance for AI coding agents (Claude Code, Codex, Copilot, Cursor and others) working in this repository.

## Purpose

The RepoWatch GitHub App: runs RepoWatch governance audits on granted repositories and keeps the results in one "RepoWatch audit" issue per repository.

## Repository map

- `src/repowatch_app/`: the app (webhooks, audit runner, rendering)
- `infra/`: AWS CDK app (`app.py`, `stack.py`)
- `scripts/`: `build_lambda.py`, `build_site.py`
- `site/`: marketing site
- `tests/`: `test_app.py`, `test_render.py`, `test_site.py`, `test_wrangler.py`
- `render.yaml`, `vercel.json`, `wrangler.toml`, `cdk.json`: deploy targets

## Commands

```bash
${PYTHON:-python3.13} -m venv .venv && . .venv/bin/activate   # any Python >= 3.13 (pyproject.toml); set PYTHON=python3.14 etc. to use another; Windows: py -3.13 -m venv .venv (or -3.14), then .venv\Scripts\activate
pip install -r requirements-dev.txt
pytest
python scripts/build_lambda.py
```

## CI

`ci.yml` runs pytest on every pull request and on `main`. Run it locally before pushing.

## Rules

- The app needs only the permissions listed in `docs/SETUP.md`; do not widen them.
- Keep audit semantics in sync with the RepoWatch repository.
- Ask before deploying to any target.
- Never commit secrets, tokens or `.env` files; document new variables by name only.
- Keep changes small and focused; match the style of the surrounding code.

## Further reading

- `docs/SETUP.md`
- `docs/privacy.md`
- `docs/MARKETPLACE_LISTING.md`
