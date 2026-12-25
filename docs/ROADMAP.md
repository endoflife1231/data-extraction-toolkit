# Roadmap

The roadmap is a sequence of small, verifiable milestones. Do not start later milestones until the current one works and has tests.

## M0 — Reliable foundation
- [x] Python package layout and project metadata
- [x] JSON job configuration
- [x] HTTP fetch + CSS selector extraction
- [x] CSV and JSON export
- [x] Basic unit tests
- [ ] Run tests in a clean local environment and fix any platform issues
- [ ] Add GitHub Actions CI

## M1 — Useful single-page extraction
- [ ] Better error messages and structured logging
- [ ] Configurable request headers and timeout
- [ ] Optional robots.txt check and configurable delay
- [ ] Selector preview / sample mode
- [ ] Duplicate and empty-row handling
- [ ] XLSX export

## M2 — Real-world page support
- [ ] Pagination (next-page selector or page URL template)
- [ ] Relative links and normalization options
- [ ] Multiple extraction jobs in one run
- [ ] Retry policy for transient network failures
- [ ] HTML fixture tests for several page layouts

## M3 — Browser-rendered pages
- [ ] Optional Playwright adapter for JavaScript-rendered pages
- [ ] Explicit opt-in; no CAPTCHA or access-control bypass
- [ ] Clear browser installation instructions

## M4 — Client-ready packaging
- [ ] Simple web UI or desktop-friendly workflow
- [ ] Sample projects and screenshots using permitted demo pages
- [ ] Reproducible build and release process
- [ ] Usage documentation and troubleshooting guide

## Release gate

A milestone is complete only when:
1. The feature works on at least one real, permitted test page.
2. Automated tests cover normal and failure cases.
3. README and example configuration are updated.
4. No secrets, private data, or client data are committed.
