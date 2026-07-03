---
name: verify-package-install
description: Verify the inbox-to-action pip package installs and works in a clean environment. Use whenever the user asks to "test the pip package", "check it works on a new machine / clean env", "verify the install", or before/after a PyPI release (twine or tag-triggered CI). Also covers twine upload preflight (.pypirc validation) since malformed .pypirc has broken uploads before.
---

# Verify inbox-to-action in a Clean Environment

Ground truth for this repo (do not guess):
- Package name on PyPI: **`inbox-to-action`** (same as the repo dir)
- Console script: **`inbox-to-action`** → `inbox_to_action.main:cli`
- Subcommands: `run | auth | mcp`. `run --mock` is fully keyless (uses bundled
  `fixtures/sample_inbox.json` and never touches real Gmail). `run` (real) and `auth`
  need Gmail OAuth client secrets; `run` also needs an LLM `PROVIDER` unless using
  `host`/`claude`.
- Extras: `[mcp]` (FastMCP server), `[anthropic]` (Anthropic SDK), `[dev]` (pytest,
  pytest-cov, pytest-mock, respx, ruff, mypy, build, twine)
- Build backend: hatchling. CI (`.github/workflows/ci.yml`) records a GitHub release on
  a `v*` tag but **does NOT auto-publish by default** — publishing is via manual
  `twine` (project-scoped token in `~/.pypirc`) unless repo var
  `PYPI_TRUSTED_PUBLISH=true` enables OIDC. So a plain tag push is not a release.
- Wheel bundles `inbox_to_action/fixtures/**` (`[tool.hatch.build.targets.wheel]`) —
  `--mock` depends on it, so verifying `run --mock` also proves the data shipped.
- Repo path has spaces — **quote every path, never `cd` inside compound commands**.

## Security invariant to re-verify on every release

`inbox-to-action` **cannot send email** — Gmail scopes are `readonly` + `compose` only,
no send scope or send call anywhere. This is enforced by `tests/test_gmail.py`. Any
clean-env verification of the dev flow (step 5) must run that test and see it pass; a
release that breaks it must not ship.

## Known recurring failures (check these first)

1. **`No module named ruff`** — ruff lives only in the `[dev]` extra. A plain
   `pip install inbox-to-action` will NOT have ruff; that is expected. Only expect ruff
   after `pip install -e ".[dev]"`.
2. **`InvalidConfiguration: Malformed`** from twine — a broken `~/.pypirc`. Run the
   preflight below before any `twine upload`.
3. **Testing against stale wheels** — always rebuild `dist/` (or install from PyPI with
   an explicit `==<version>`) so you verify the artifact you think you're verifying.

## Procedure

### 1. Build fresh artifacts (skip if verifying a version already on PyPI)

```bash
rm -rf "/Users/tarungupta/Making It Big/Claude/inbox-to-action/dist"
python -m build "/Users/tarungupta/Making It Big/Claude/inbox-to-action"   # or: hatch build
ls "/Users/tarungupta/Making It Big/Claude/inbox-to-action/dist"           # expect .whl + .tar.gz for current pyproject version
```

### 2. Create a throwaway environment (Python >= 3.11)

```bash
python3 -m venv /tmp/i2a-verify
/tmp/i2a-verify/bin/python -m pip install --quiet --upgrade pip
```

### 3. Install the real package

From the freshly built wheel:
```bash
/tmp/i2a-verify/bin/pip install "/Users/tarungupta/Making It Big/Claude/inbox-to-action/dist/"inbox_to_action-*.whl
```
Or from PyPI (verifies the published release, pin the version):
```bash
/tmp/i2a-verify/bin/pip install "inbox-to-action==<version>"
```

### 4. Smoke tests (no keys required — `--mock` is keyless)

Run in a scratch dir, NOT the repo:

```bash
mkdir -p /tmp/i2a-verify-work
/tmp/i2a-verify/bin/inbox-to-action --help          # prints usage, exit 0
/tmp/i2a-verify/bin/python -c "import inbox_to_action.main; print('imports OK')"
```

Keyless end-to-end via mock fixtures (also proves the wheel bundled `fixtures/`):
```bash
(cd /tmp/i2a-verify-work && /tmp/i2a-verify/bin/inbox-to-action run --mock --no-drafts)
# Expect a triage-report.md written from sample_inbox.json, exit 0, no Gmail calls.
```

Drafts-only / no-key gating (proves real run doesn't silently do the wrong thing):
```bash
(cd /tmp/i2a-verify-work && /tmp/i2a-verify/bin/inbox-to-action run) ; echo "exit=$?"
# Expect a friendly "authenticate first / no credentials" message — NOT a traceback,
# and NEVER an attempt to send.
```

MCP extra, if verifying it:
```bash
/tmp/i2a-verify/bin/pip install "inbox-to-action[mcp]"
/tmp/i2a-verify/bin/python -c "import inbox_to_action.mcp_server; print('mcp OK')"
```

### 5. Dev-flow check (only when verifying the dev experience)

```bash
/tmp/i2a-verify/bin/pip install -e "/Users/tarungupta/Making It Big/Claude/inbox-to-action[dev,mcp]"
/tmp/i2a-verify/bin/ruff check "/Users/tarungupta/Making It Big/Claude/inbox-to-action/inbox_to_action/"
/tmp/i2a-verify/bin/mypy --config-file "/Users/tarungupta/Making It Big/Claude/inbox-to-action/pyproject.toml"
/tmp/i2a-verify/bin/pytest "/Users/tarungupta/Making It Big/Claude/inbox-to-action/tests" -q
# The suite includes tests/test_gmail.py — the never-send invariant. It MUST pass.
```

### 6. Twine upload preflight (only when a manual upload is planned)

This repo publishes via manual `twine` by default (unless `PYPI_TRUSTED_PUBLISH=true`):

```bash
/tmp/i2a-verify/bin/pip install twine
/tmp/i2a-verify/bin/twine check "/Users/tarungupta/Making It Big/Claude/inbox-to-action/dist/"*
# .pypirc syntax check — catches "InvalidConfiguration: Malformed" BEFORE the upload traceback:
python3 -c "import configparser,os; p=os.path.expanduser('~/.pypirc'); c=configparser.ConfigParser(); c.read(p); print('sections:', c.sections())"
```
A valid `~/.pypirc` needs a `[pypi]` section with `username = __token__` and an
`api-token` password. If `configparser` raises, fix `.pypirc` first — do not retry the
upload.

### 7. Tear down and report

```bash
rm -rf /tmp/i2a-verify /tmp/i2a-verify-work
```

Report: version verified, install source (wheel vs PyPI), each smoke result
(help / import / `run --mock` / no-key gating / mcp import), whether
`tests/test_gmail.py` passed (never-send invariant), and any preflight findings.
