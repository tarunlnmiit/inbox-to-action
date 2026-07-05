# Summary

<!-- What does this PR change and why? -->

## Checklist

- [ ] Tests pass locally (`pytest --cov=.`) and new behavior has tests
- [ ] Lint clean (`ruff check inbox_to_action/`) and types clean (`mypy`)
- [ ] **Never-send invariant intact** — no Gmail `send` scope, no send API call
      (see `tests/test_gmail.py` and [SECURITY.md](../SECURITY.md))
- [ ] No secrets, tokens, or personal email content in the diff
- [ ] Docs updated if user-facing behavior changed (README / docs/ / CHANGELOG.md)
