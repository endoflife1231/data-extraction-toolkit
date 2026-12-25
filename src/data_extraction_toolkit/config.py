"""Load and validate extraction job configuration."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


class ConfigError(ValueError):
    """Raised when an extraction configuration is invalid."""


def load_config(path: str | Path) -> dict[str, Any]:
    """Load a JSON config file and validate its required fields."""
    config_path = Path(path)
    try:
        data = json.loads(config_path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise ConfigError(f"Cannot read config file: {config_path}") from exc
    except json.JSONDecodeError as exc:
        raise ConfigError(f"Invalid JSON in config file: {exc}") from exc

    if not isinstance(data, dict):
        raise ConfigError("Config root must be a JSON object.")

    url = data.get("url")
    if not isinstance(url, str):
        raise ConfigError("'url' must be a string.")

    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ConfigError("'url' must be an absolute HTTP or HTTPS URL.")

    items_selector = data.get("items_selector", "")
    if not isinstance(items_selector, str):
        raise ConfigError("'items_selector' must be a string.")

    fields = data.get("fields")
    if not isinstance(fields, dict) or not fields:
        raise ConfigError("'fields' must be a non-empty object.")

    for name, definition in fields.items():
        if not isinstance(name, str) or not name.strip():
            raise ConfigError("Field names must be non-empty strings.")
        if not isinstance(definition, dict):
            raise ConfigError(f"Definition for field '{name}' must be an object.")
        selector = definition.get("selector")
        if not isinstance(selector, str) or not selector.strip():
            raise ConfigError(f"Field '{name}' requires a non-empty CSS 'selector'.")
        attribute = definition.get("attribute", "text")
        if not isinstance(attribute, str) or not attribute.strip():
            raise ConfigError(f"Field '{name}' attribute must be a non-empty string.")

    return data
