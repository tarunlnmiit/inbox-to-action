# Security Policy

`inbox-to-action` connects to a live email account via OAuth. Security is a first-class
concern. This document states the guarantees, the trust boundaries, and how to report a
vulnerability.

## The never-send invariant

**This tool cannot send email.** It requests only the Gmail scopes:

- `https://www.googleapis.com/auth/gmail.readonly`
- `https://www.googleapis.com/auth/gmail.compose`

There is **no `gmail.send` scope and no send API call anywhere in the codebase.**
Replies are saved as **Gmail drafts** for you to review and send manually. This is
enforced by an automated test (`tests/test_gmail.py`) that fails the build if a send
scope or send call is ever introduced. `--mock` mode never writes to real Gmail.

## Trust boundaries

- **OAuth tokens** are stored locally (`~/.config/inbox-to-action/tokens/`). They grant
  read + draft access to your mailbox. Protect them like any credential; revoke access
  in your Google Account if a machine is compromised.
- **Email content and LLM providers** — depending on `PROVIDER`, your email subjects and
  bodies may be transmitted to a third-party cloud for classification. See
  [PRIVACY.md](PRIVACY.md) for the exact per-provider breakdown. Choose `ollama` (local)
  or `claude` (keyless) to keep content on-device.
- **Secrets** (`.env`, `config.json`, `client_secret*.json`, tokens) are gitignored and
  scanned in CI (gitleaks). They must never be committed.

## Prompt injection

Email bodies flow into LLM prompts. A hostile email can attempt to steer its own
classification or the text of a drafted reply (prompt injection). The design mitigates
the worst case: the tool **never sends anything automatically** and **never treats
extracted content as commands** — every draft is saved for human review before it can
leave your account, and classification only assigns one of four fixed categories. Do not
extend the tool to auto-send or to execute instructions found inside email content.

## Reporting a vulnerability

Please report security issues **privately** — do not open a public issue for an
exploitable vulnerability.

- Use GitHub's **[private vulnerability reporting](https://github.com/tarunlnmiit/inbox-to-action/security/advisories/new)**
  (Security → Report a vulnerability), or
- open a minimal public issue asking for a private contact channel if the above is
  unavailable.

Please include: affected version, reproduction steps, and impact. We aim to acknowledge
within a few days. Coordinated disclosure is appreciated — give us a chance to ship a fix
before public details.

## Supported versions

This is a young project; only the latest published version on PyPI receives fixes.
