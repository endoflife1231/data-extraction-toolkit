# Data Extraction Toolkit

A practical Python toolkit for turning **publicly accessible web pages** into structured CSV or JSON data.

The first milestone is intentionally small: configure a page URL, identify repeating items with a CSS selector, map fields, run the extractor, and export the result. The goal is a reliable tool that can be demonstrated and delivered to small freelance clients, not a giant scraping framework.

## Current status

**Starter scaffold / MVP in development.** The CLI and basic CSS extraction flow are the first implementation target. Features listed in the roadmap are not claimed to exist until implemented and tested.

## What it is for

- Extracting product names, prices, links, descriptions, and similar public page data.
- Collecting structured information from directories, catalogs, listings, and public articles.
- Exporting results to CSV or JSON.
- Repeating a task from a saved JSON configuration.

## What it is not for

- Bypassing logins, paywalls, CAPTCHA, access controls, or anti-bot protections.
- Scraping private or personal data without a lawful basis.
- Sending automated applications, messages, purchases, or other actions on third-party sites.
- Ignoring a site's terms, robots rules, or applicable law.

Only use it on pages and data you are authorized to access. Keep request rates low and respect site policies.

## Quick start

Requires Python 3.10+.

### 1. Install

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS / Linux:
source .venv/bin/activate

python -m pip install -e ".[dev]"
```

### 2. Create a config

Save as `examples/products.json`:

```json
{
  "url": "https://example.com/products",
  "items_selector": "article.product",
  "fields": {
    "name": {
      "selector": "h2 a",
      "attribute": "text"
    },
    "url": {
      "selector": "h2 a",
      "attribute": "href"
    },
    "price": {
      "selector": ".price",
      "attribute": "text"
    }
  }
}
```

Replace the example URL and CSS selectors with selectors from the page you are authorized to extract.

### 3. Run

```bash
detk extract --config examples/products.json --output output/products.csv
detk extract --config examples/products.json --output output/products.json
```

Supported output formats in the initial milestone: CSV and JSON. The output format is inferred from the file extension.

### 4. Run tests

```bash
pytest
ruff check .
```

## Configuration reference

- `url`: absolute HTTP or HTTPS page URL.
- `items_selector`: CSS selector matching one repeating item/card/row.
- `fields`: object mapping output column names to field definitions.
- `fields.<name>.selector`: CSS selector evaluated inside each item.
- `fields.<name>.attribute`: `text` (default), `href`, `src`, or another HTML attribute.

If `items_selector` is omitted, the document itself is treated as one item.

## Project structure

```text
src/data_extraction_toolkit/
  __init__.py
  cli.py
  config.py
  extractor.py
  exporters.py
tests/
examples/
docs/
```

## Development workflow

1. Read `docs/ROADMAP.md` and `docs/ARCHITECTURE.md`.
2. Work in a feature branch; do not make broad rewrites without a reason.
3. Implement one small milestone at a time.
4. Add or update tests for every behavior change.
5. Run `pytest` and `ruff check .`.
6. Review the diff before merging.

For an AI coding agent, start with `docs/QWEN_START_PROMPT.md`. It contains project constraints and the first implementation task.

## License

No open-source license has been selected yet. Until a license is added, normal copyright applies; public visibility does not grant permission to reuse the code.
