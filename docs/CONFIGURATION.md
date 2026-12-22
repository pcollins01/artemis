# Artemis — Configuration & Environment Reference

<!--
MAINTENANCE CONTRACT:
Whenever you add, rename, or remove an environment variable in .env.example,
you MUST update this file in the same commit.
Automated CI guard: tests/unit/test_docs_sync.py verifies every active key in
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
- `ADB_DEVICE_SERIAL` — Target a specific Android device by its serial (overrides auto-detection).
- `ARTEMIS_KEEP_DEVICE_AWAKE` — Keep device display awake during automation (`true` / `false`).
- `ARTEMIS_HIERARCHY_BACKEND` — UI hierarchy backend (`auto` | `helper` | `uiautomator`).
- `ARTEMIS_HELPER_AUTO_INSTALL` — Allow tasks to auto-install/upgrade the Accessibility Helper APK (`true` / `false`).

## Execution Defaults
- `ARTEMIS_DEFAULT_PROFILE` — Default execution profile (`flash` or `pro`).

## MCP Server & Notification Hooks
- `ARTEMIS_STANDALONE` — Force embedded/standalone task execution, bypassing the Artemis Daemon scheduler (`1`/`true`/`yes`).
- `ARTEMIS_DESKTOP_NOTIFY` — Native desktop notifications for task events. Set to `0`/`false`/`no`/`off` to disable; auto-disabled in CI unless explicitly enabled.
- `ARTEMIS_NOTIFY_CMD`, `MCP_NOTIFY_COMMAND` — Custom shell command for notifications; placeholders `{title}`, `{message}`, `{conversation_id}`, `{event_type}`, and `{trace_id}` are substituted before execution.
- `ARTEMIS_WEBHOOK_URL`, `MCP_NOTIFICATION_WEBHOOK`, `OPENCLAW_WEBHOOK_URL` — HTTP/HTTPS webhook URL(s) that receive task events (checked in this priority order).

> **Security note:** `ARTEMIS_NOTIFY_CMD` runs an arbitrary shell command with substituted event text, so only set it in a trusted environment. If desktop notifications are not needed, set `ARTEMIS_DESKTOP_NOTIFY=false` so no pop-up notification path is active.

## Config & Path Overrides
- `ARTEMIS_ARTEMIS_JSONC` — Path override for the main `artemis.jsonc` configuration file.
- `ARTEMIS_CONFIG_DIR` — Directory holding LLM config profiles (`llm-config.json` / `llm-config.override.jsonc`).
- `ARTEMIS_APP_DIR` — Central application directory for configs, DBs, and traces (highest precedence; alias `ANTIGRAVITY_APP_DIR` also honored).
- `ARTEMIS_TRACES_DIR` — Directory where task traces are stored (overrides the default under the app dir).
- `ARTEMIS_USE_USER_DIR` — Force mutable runtime state (`.env`, traces, configs) into the per-user application directory (`true`).
