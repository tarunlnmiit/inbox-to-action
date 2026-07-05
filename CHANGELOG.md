# Changelog

All notable changes to `inbox-to-action` are documented here. Format follows
[Keep a Changelog](https://keepachangelog.com/); this project uses
[Semantic Versioning](https://semver.org/).

## [0.2.11] — 2026-07-05

### Added
- MCP tools now ship full metadata: per-tool `ToolAnnotations` (title, readOnly/
  destructive/idempotent/openWorld hints), per-parameter descriptions via
  `Annotated[..., Field(...)]`, and structured output schemas (FastMCP auto).
  Improves registry quality scoring and host UX.

### Changed
- `mcp` extra now requires `mcp>=1.9` (ToolAnnotations support).

## [0.2.10] — 2026-07-05

> Note: 0.2.9 was tagged on GitHub but never uploaded to PyPI; 0.2.10 supersedes it
> everywhere (PyPI, MCP registries).

### Added
- Glama listing: live server page, deploy release (Docker build via uv venv), and the
  official Glama server card in the README.
- GitHub repo topics + custom social preview card for link unfurls.
- PEP 561 `py.typed` marker — the package now advertises its inline type hints to
  downstream `mypy`/`pyright` users (plus `Typing :: Typed` and explicit
  Python 3.11/3.12/3.13 classifiers on PyPI).
- CI status badge in the README.
- `.github/PULL_REQUEST_TEMPLATE.md` — checklist including the never-send invariant.
- `.github/dependabot.yml` — weekly grouped pip updates + GitHub Actions updates.
- CI: coverage upload to Codecov (tokenless OIDC, non-blocking) + coverage badge
  in the README.

## [0.2.9] — 2026-07-03

### Added
- `skills/verify-package-install/SKILL.md` — a publish-verify checklist (fresh
  `dist/`, throwaway venv, wheel/PyPI smoke tests, `[mcp]` extra, twine preflight)
  that re-verifies the never-send invariant (`tests/test_gmail.py`) on every release.

### Fixed
- `server.json` version fields brought up to date (were lagging at `0.2.7`).

## [0.2.8] — 2026-07-03

### Added
- `PRIVACY.md` — "what leaves your machine" per-provider breakdown; local/keyless
  providers keep email content on-device, cloud providers transmit it.
- `SECURITY.md` — never-send invariant, trust boundaries, prompt-injection note, and a
  private vulnerability-disclosure path.
- `CHANGELOG.md` (this file).
- CI: `mypy` type check, `gitleaks` secret scan, and an 85% coverage gate
  (`--cov-fail-under` via `[tool.coverage.report]`).
- README: prominent **"What leaves your machine"** privacy section and a `.gitignore`
  note for the generated report/tasks files.

### Fixed
- Type-annotated `_OPENAI_COMPAT` and the auth `_client_secret` override so the codebase
  passes `mypy` cleanly.
- README coverage claim corrected to the actual **89%**.

## [0.2.7] — 2026-07-02
- Added the `mcp-name` marker to the README for MCP-registry ownership.

## [0.2.6] — 2026-07-02
- Load `.env` from the user's current working directory after a `pip install`
  (`find_dotenv(usecwd=True)`), so a project-local `.env` is picked up.

## [0.2.5] — 2026-07-02
- Degrade gracefully on non-JSON model replies for OpenAI-compatible providers instead
  of crashing; locked with a regression test.

## [0.2.4] — 2026-07-02
- Handle empty `claude` CLI structured output with a prompt-embedded fallback and a clear
  error instead of a silent failure.

## [0.2.3] — 2026-07-02
- Harden `extract_tasks` against non-array `tasks` shapes (coerce/drop malformed output).

## [0.2.2] — 2026-07-02
- Remove the Outlook provider; Gmail-only. (The multi-account abstraction stays.)

## [0.2.1] — 2026-07-01
- Guard against an empty `choices` array from rate-limited OpenAI-compatible responses;
  raise a clean `LLMError`. Import-sort cleanup.

## [0.2.0] — 2026-07-01
- First public packaging: PyPI release, console script, `[mcp]`/`[all]` extras, CI
  publish job (OIDC, opt-in), README badges, SETUP/CONTRIBUTING/CLAUDE docs, issue
  templates, distribution manifests (Official MCP Registry `server.json`, Smithery
  `smithery.yaml`), Docker image, and the full `docs/` guide set.

## [0.1.0]
- Initial internal build: one-pass Gmail triage (classify → summarize → extract tasks →
  draft replies → flag calendar → `triage-report.md`), pluggable LLM providers
  (openrouter/ollama/nim/openai/anthropic/claude/host), configurable triage rules +
  instructions, multi-account Gmail, Telegram + Todoist integrations, MCP server + Skill.

[0.2.8]: https://github.com/tarunlnmiit/inbox-to-action/releases/tag/v0.2.8
[0.2.7]: https://github.com/tarunlnmiit/inbox-to-action/releases/tag/v0.2.7
[0.2.6]: https://github.com/tarunlnmiit/inbox-to-action/releases/tag/v0.2.6
[0.2.5]: https://github.com/tarunlnmiit/inbox-to-action/releases/tag/v0.2.5
[0.2.4]: https://github.com/tarunlnmiit/inbox-to-action/releases/tag/v0.2.4
[0.2.3]: https://github.com/tarunlnmiit/inbox-to-action/releases/tag/v0.2.3
[0.2.2]: https://github.com/tarunlnmiit/inbox-to-action/releases/tag/v0.2.2
[0.2.1]: https://github.com/tarunlnmiit/inbox-to-action/releases/tag/v0.2.1
[0.2.0]: https://github.com/tarunlnmiit/inbox-to-action/releases/tag/v0.2.0
