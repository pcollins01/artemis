# Agent Instructions — `artemis`

## Mandatory Documentation Sync Rule
Whenever you change:
- Environment variables in `.env.example`
- CLI commands, device/ADB helpers, or execution profiles
- Model providers, OCR backends, or Docker runtime config

You **MUST** update `README.md` or `docs/CONFIGURATION.md` in the **same commit**.
- `tests/unit/test_docs_sync.py` enforces in CI (`pytest`) that every active key in `.env.example` is documented. Never weaken or bypass it.

## Security & Workspace Rules
- Never commit API keys, `.env` files, or device serial numbers.
- When checked out inside a parent workspace that maintains `AGENTS.md` / `portfolio.html` (for example `c:\dev\`), keep those parent architecture docs synchronized on architectural, hosting, or AI changes; not applicable in standalone upstream clones.
