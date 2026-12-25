# Qwen Coder — project handoff prompt

You are working in the repository `data-extraction-toolkit`.

## Product goal

Build a dependable, beginner-friendly Python tool that extracts structured data from publicly accessible web pages and exports it for small freelance jobs. Prioritize a working, demonstrable product over architecture for its own sake.

## Before changing code

1. Read `README.md`, `docs/ARCHITECTURE.md`, and `docs/ROADMAP.md`.
2. Inspect the entire existing source and tests.
3. Run the existing tests and lint checks.
4. Report the actual state before editing. Do not assume the README or roadmap is perfectly accurate.

## Rules

- Do not rewrite the project from scratch.
- Do not add dependencies unless a concrete feature requires them.
- Do not add a web UI, database, Docker, queues, async architecture, or plugin system unless a milestone requires it.
- Do not silently change public interfaces or config format.
- Keep functions small and typed where useful.
- Add tests for every behavior change. Tests must use local fixtures/mocks, not live websites.
- Never commit credentials, cookies, tokens, private client data, or downloaded datasets.
- Do not implement CAPTCHA solving, login bypass, paywall bypass, access-control circumvention, or stealth techniques.
- Respect site terms, robots rules, rate limits, privacy, and applicable law.
- If a requirement is ambiguous, explain the ambiguity and choose the simplest reversible implementation.

## First task

Complete **M0 verification**, not new features:

1. Inspect the current repository.
2. Install the project in editable mode with dev dependencies.
3. Run `pytest` and `ruff check .`.
4. Fix only reproducible failures.
5. Add a GitHub Actions workflow for supported Python versions.
6. Confirm that `detk --help` works and that an extraction can be tested using mocked/local HTML without relying on a live site.
7. Update the roadmap checkboxes and README status accurately.

## Expected response

At the end, provide:
- Files changed and why.
- Commands executed and their actual results.
- Tests added and test results.
- Known limitations and the next smallest useful task.

Do not claim a command or test passed unless you actually ran it.
