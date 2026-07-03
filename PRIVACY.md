# Privacy — what leaves your machine

`inbox-to-action` reads your email. This page states exactly where that content
goes, so you can pick a setup that matches your comfort level.

## The short version

- **Your email never gets sent anywhere by this tool.** It has no `send` scope and
  no send API call (see [SECURITY.md](SECURITY.md)). Replies are saved as Gmail
  **drafts** only.
- **Where your email *content* (subjects + bodies) goes for classification depends
  entirely on the LLM provider you choose.** Some keep it on your machine; some
  transmit it to a third party.
- **The default provider (`openrouter`) is a cloud provider** — the out-of-the-box
  `run` sends email content to OpenRouter. If that's not what you want, switch to a
  local or keyless provider before your first real run (see the table below).

## What leaves your machine, by provider

Set the provider with `PROVIDER=<name>` (env or `.env`).

| Provider (`PROVIDER=`) | Email content goes to | Key needed | Notes |
|---|---|---|---|
| `ollama` | **Nowhere — stays on your machine** | none | Fully local models. Best for privacy. |
| `claude` | **Nowhere new — your existing Claude Code / Anthropic session** | none (keyless) | Uses the local `claude` CLI login. No separate cloud upload beyond your existing Anthropic relationship. |
| `host` (MCP / Skill in Claude Code) | Your existing Claude Code session | none | Claude Code is the LLM; no extra provider. |
| `openrouter` **(default)** | **OpenRouter (cloud, third party)** | API key | Routes to whichever model you pick; email content transits OpenRouter + the chosen model host. |
| `openai` | **OpenAI (cloud, third party)** | API key | |
| `nim` | **NVIDIA NIM (cloud, third party)** | API key | |
| `anthropic` | **Anthropic (cloud)** | key or keyless `ant auth login` | |

> **Privacy default recommendation:** use `ollama` (local) or `claude` (keyless) if
> you don't want your email subjects and bodies transmitted to a third-party cloud.

## Other outbound data (opt-in only)

These are off unless you pass the flag:

- **`--telegram`** — sends email **subjects + extracted tasks** to Telegram's servers
  (into your own chat). Notification only; never sends email.
- **`--todoist`** — sends **extracted task text** to Todoist's API.

## What is stored locally

- **OAuth tokens** — `~/.config/inbox-to-action/tokens/<id>.json` (and the legacy
  `token.json`). These grant read + draft access to your Gmail; keep them private.
- **`triage-report.md` and `tasks.md`** — written to the directory you run from.
  **They contain private email content.** If you run inside a git repository, add
  them to your `.gitignore` so you don't accidentally commit your inbox:

  ```gitignore
  triage-report.md
  tasks.md
  ```

- **`config.json` / `.env`** — your rules, instructions, and keys. Gitignored in this
  repo; keep them out of version control in yours too.

## Telemetry

None. This tool sends no analytics, usage pings, or crash reports anywhere.
