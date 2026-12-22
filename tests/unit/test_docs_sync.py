"""Automated CI guard ensuring docs stay in sync with .env.example."""

from __future__ import annotations

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]


def _combined_docs() -> str:
    parts: list[str] = []
    for p in [REPO_ROOT / "README.md", *sorted((REPO_ROOT / "docs").glob("*.md"))]:
        if p.exists():
            parts.append(p.read_text(encoding="utf-8"))
    return "\n".join(parts)


def _parse_env_example_keys(path: Path) -> list[str]:
    keys: list[str] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key = line.split("=", 1)[0].strip()
        if key:
            keys.append(key)
    return sorted(set(keys))


def test_env_example_keys_documented() -> None:
    docs = _combined_docs()
    missing = [k for k in _parse_env_example_keys(REPO_ROOT / ".env.example") if k not in docs]
    assert not missing, f"Env vars in .env.example missing from README.md / docs/*.md: {missing}"
