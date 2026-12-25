# Roadmap

The roadmap is a sequence of small, verifiable milestones. Do not start later milestones until the current one works and has tests.

## M0 — Reliable foundation
- [x] Python package layout and project metadata
- [x] JSON job configuration
- [x] HTTP fetch + CSS selector extraction
- [x] CSV and JSON export
- [x] Basic unit tests
- [x] Run tests in a clean local environment and fix any platform issues
  (verified in fresh venvs on Python 3.11 and 3.12; all tests pass, Ruff clean)
- [x] Add GitHub Actions CI (workflow file `.github/workflows/ci.yml` exists;
  see note below)

### M0 verification status (audit of 2026-12-26)

Completed during the M0 audit:
- Fixed CSV export crash on heterogeneous records (`exporters.py`) plus regression tests.
- Full local test suite passes on Python 3.11 and 3.12 clean virtual environments.
- `ruff check .` passes; static checks with `--target-version py310/311/312` pass.
- Public function signatures verified unchanged between `main` and the audit branch.

Outstanding / not yet verified:
- **Remote CI has NOT been verified.** The workflow was added locally but the
  changes have not been pushed to GitHub (no remote is configured for this
  workspace), so no Actions run has been observed. This item stays open until
  a push triggers a green run on the `ci.yml` matrix (Python 3.10/3.11/3.12).
- Python 3.10 runtime verification could not be performed locally (interpreter
  unavailable); only static analysis (AST parse, Ruff target-version, dependency
  wheel availability for cp310/any) supports 3.10 compatibility.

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
