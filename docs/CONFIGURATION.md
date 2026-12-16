# Artemis — Configuration & Environment Reference

<!--
MAINTENANCE CONTRACT:
Whenever you add, rename, or remove an environment variable in .env.example,
you MUST update this file in the same commit.
Automated CI guard: tests/test_docs_sync.py verifies every active key in
.env.example is documented in README.md or docs/*.md.
-->

## LLM Providers
- `GEMINI_API_KEY` — Google Gemini API key.
- `GOOGLE_API_KEY` — Alternative Google AI API key.
- `OPENAI_API_KEY` — OpenAI API key.
- `ANTHROPIC_API_KEY` — Anthropic Claude API key.
- `OPEN_ROUTER_API_KEY` — OpenRouter API key.
- `XAI_API_KEY` — xAI Grok API key.

## OCR & Vision
- `OCR_API_KEY` — Optional Google Cloud Vision OCR API key.

## Android ADB & Device Control
- `ADB_HOST` — ADB server hostname (default `127.0.0.1`).
- `ADB_PORT` — ADB server port (default `5037`).
- `ARTEMIS_KEEP_DEVICE_AWAKE` — Keep device display awake during automation (`true` / `false`).
- `ARTEMIS_HIERARCHY_BACKEND` — UI hierarchy backend (`auto` | `helper` | `uiautomator`).
- `ARTEMIS_HELPER_AUTO_INSTALL` — Allow tasks to auto-install/upgrade the Accessibility Helper APK (`true` / `false`).

## Execution Defaults
- `ARTEMIS_DEFAULT_PROFILE` — Default execution profile (`flash` or `pro`).
