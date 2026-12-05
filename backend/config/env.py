"""Lightweight .env loader and typed environment helpers."""

from __future__ import annotations

import os
from pathlib import Path


def load_dotenv(env_path: Path) -> None:
    """Load key=value pairs from a .env file into os.environ without overriding existing vars."""
    if not env_path.is_file():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key:
            os.environ.setdefault(key, value)


def env_str(key: str, default: str = "") -> str:
    """Return string environment variable."""
    return os.environ.get(key, default)


def env_bool(key: str, default: bool = False) -> bool:
    """Return boolean environment variable."""
    val = os.environ.get(key)
    if val is None:
        return default
    return val.strip().lower() in {"1", "true", "yes", "on"}


def env_int(key: str, default: int) -> int:
    """Return integer environment variable."""
    val = os.environ.get(key)
    if val is None:
        return default
    return int(val.strip())


def env_list(key: str, default: str = "") -> list[str]:
    """Return comma-separated environment variable as a list of stripped strings."""
    raw = os.environ.get(key, default)
    return [item.strip() for item in raw.split(",") if item.strip()]
