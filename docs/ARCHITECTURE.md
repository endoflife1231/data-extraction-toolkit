# Architecture

## Current data flow

```text
JSON job config
      |
      v
 config.py  ---> validate URL, selectors, and fields
      |
      v
 extractor.py ---> httpx fetch ---> BeautifulSoup CSS selection
      |
      v
 list[dict[str, str]]
      |
      v
 exporters.py ---> CSV / JSON
      |
      v
      CLI
```

## Design constraints

- Keep the first version synchronous and easy to debug.
- Keep network fetching, parsing, export, and CLI concerns separate.
- Keep configuration human-readable and versionable.
- Prefer small functions with explicit inputs and outputs.
- Make the core extraction logic testable with local HTML fixtures; tests must not depend on external websites.
- Add browser automation only as an optional adapter, not as a mandatory dependency.

## Known limitations

- One page per job; no pagination yet.
- Static HTML only; JavaScript-rendered content is not supported yet.
- CSS selectors are required; no visual selector builder.
- CSV and JSON only; XLSX is planned.
- The initial fetcher does not yet implement robots.txt checks, throttling, retries, or proxy support. Add responsible request controls before scaling usage.
