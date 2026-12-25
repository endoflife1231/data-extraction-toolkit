"""Fetch a public page and extract records using CSS selectors."""

from __future__ import annotations

from typing import Any
from urllib.parse import urljoin

import httpx
from bs4 import BeautifulSoup, Tag


class ExtractionError(RuntimeError):
    """Raised when a page cannot be fetched or parsed."""


def fetch_html(url: str, timeout: float = 20.0, user_agent: str = "DataExtractionToolkit/0.1") -> str:
    """Fetch HTML from a public HTTP(S) URL."""
    headers = {"User-Agent": user_agent}
    try:
        response = httpx.get(url, headers=headers, timeout=timeout, follow_redirects=True)
        response.raise_for_status()
    except httpx.HTTPError as exc:
        raise ExtractionError(f"Request failed for {url}: {exc}") from exc
    return response.text


def _read_value(item: Tag, selector: str, attribute: str, base_url: str) -> str:
    node = item.select_one(selector)
    if node is None:
        return ""

    if attribute == "text":
        value = node.get_text(" ", strip=True)
    else:
        raw_value = node.get(attribute)
        if isinstance(raw_value, list):
            value = " ".join(str(part) for part in raw_value)
        else:
            value = str(raw_value).strip() if raw_value is not None else ""

    if attribute in {"href", "src"} and value:
        return urljoin(base_url, value)
    return value


def extract_records(html: str, config: dict[str, Any]) -> list[dict[str, str]]:
    """Extract one dictionary per matching item element."""
    soup = BeautifulSoup(html, "html.parser")
    items_selector = config.get("items_selector", "")
    items = soup.select(items_selector) if items_selector else [soup]

    records: list[dict[str, str]] = []
    for item in items:
        if not isinstance(item, (Tag, BeautifulSoup)):
            continue
        record: dict[str, str] = {}
        for field_name, definition in config["fields"].items():
            record[field_name] = _read_value(
                item,
                definition["selector"],
                definition.get("attribute", "text"),
                config["url"],
            )
        records.append(record)

    return records


def run_extraction(config: dict[str, Any], timeout: float = 20.0) -> list[dict[str, str]]:
    """Fetch and extract records for one configured page."""
    html = fetch_html(config["url"], timeout=timeout)
    return extract_records(html, config)
