import pytest

from data_extraction_toolkit.extractor import ExtractionError, fetch_html


def test_fetch_html_returns_body(monkeypatch):
    class FakeResponse:
        text = "<html>ok</html>"

        def raise_for_status(self):
            return None

    calls = {}

    def fake_get(url, headers=None, timeout=None, follow_redirects=None):
        calls["url"] = url
        calls["headers"] = headers
        calls["timeout"] = timeout
        calls["follow_redirects"] = follow_redirects
        return FakeResponse()

    monkeypatch.setattr("data_extraction_toolkit.extractor.httpx.get", fake_get)

    assert fetch_html("https://example.com", timeout=5.0) == "<html>ok</html>"
    assert calls["url"] == "https://example.com"
    assert calls["timeout"] == 5.0
    assert calls["follow_redirects"] is True
    assert "User-Agent" in calls["headers"]


def test_fetch_html_wraps_network_errors(monkeypatch):
    import httpx

    def fake_get(*args, **kwargs):
        raise httpx.ConnectError("boom")

    monkeypatch.setattr("data_extraction_toolkit.extractor.httpx.get", fake_get)

    with pytest.raises(ExtractionError):
        fetch_html("https://example.com")
