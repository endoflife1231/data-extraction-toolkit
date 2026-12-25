import json

import pytest

from data_extraction_toolkit.config import ConfigError, load_config


def test_load_valid_config(tmp_path):
    path = tmp_path / "job.json"
    path.write_text(
        json.dumps(
            {
                "url": "https://example.com",
                "items_selector": "article",
                "fields": {"title": {"selector": "h2"}},
            }
        ),
        encoding="utf-8",
    )

    assert load_config(path)["url"] == "https://example.com"


def test_rejects_non_http_url(tmp_path):
    path = tmp_path / "job.json"
    path.write_text(
        json.dumps(
            {
                "url": "file:///etc/passwd",
                "fields": {"title": {"selector": "h2"}},
            }
        ),
        encoding="utf-8",
    )

    with pytest.raises(ConfigError):
        load_config(path)
