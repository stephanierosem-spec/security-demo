# Dependency Security Demo

This is a minimal Python project designed to demonstrate:

- `pip-audit` scanning a `requirements.txt` file for known vulnerabilities
- GitHub Dependabot detecting vulnerable dependencies
- Security dashboards (e.g., Snyk) for dependency security

## Files

- `requirements.txt` — intentionally uses older, vulnerable versions of popular packages.
- `app.py` — a tiny Flask app that uses `requests`.
- `README.md` — this file.

## Quickstart

```bash
pip install -r requirements.txt
pip install pip-audit
pip-audit -r requirements.txt
```
