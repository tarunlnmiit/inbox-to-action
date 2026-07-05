"""MCP server — lets Claude Code drive inbox-to-action keyless.

Claude Code is the LLM here, so this server exposes IO tools only. The host
fetches emails, reasons over them (classify / summarize / extract / draft) on
its own, then calls these tools to persist drafts, tasks, and the report. No
provider key is needed.

Run: `python -m inbox_to_action.mcp_server`  (or `inbox-to-action mcp`).
Register in Claude Code:
  `claude mcp add inbox-to-action -- python -m inbox_to_action.mcp_server`
This is also the Docker CMD that the Glama listing builds.
"""

from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path
from typing import Annotated

from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from pydantic import Field

from inbox_to_action.models import Task
from inbox_to_action.tools import gmail
from inbox_to_action.tools import tasks as tasks_tool

mcp = FastMCP("inbox-to-action")


@mcp.tool(
    annotations=ToolAnnotations(
        title="Fetch unread emails",
        readOnlyHint=True,
        destructiveHint=False,
        idempotentHint=True,
        openWorldHint=True,
    )
)
def fetch_emails(
    since: Annotated[
        str, Field(description="Look-back window for unread mail, e.g. '24h' or '3d'.")
    ] = "24h",
    mock: Annotated[
        bool,
        Field(description="If true, return the bundled sample inbox instead of real Gmail."),
    ] = True,
) -> str:
    """Fetch unread emails (JSON list). Use mock=True for the fixture demo.

    Returns a JSON array of {id, sender, subject, body, thread_id, received}.
    Reason over these yourself: classify each, summarize long ones, extract
    tasks and draft replies for action_needed items, then call the IO tools.
    """
    emails = gmail.fetch_emails(since=since, mock=mock)
    return json.dumps([asdict(e) for e in emails], indent=2)


@mcp.tool(
    annotations=ToolAnnotations(
        title="Save Gmail draft (never sends)",
        readOnlyHint=False,
        destructiveHint=False,
        idempotentHint=False,
        openWorldHint=True,
    )
)
def save_gmail_draft(
    to: Annotated[str, Field(description="Recipient email address.")],
    subject: Annotated[str, Field(description="Draft subject line.")],
    body: Annotated[str, Field(description="Plain-text draft body.")],
    thread_id: Annotated[
        str, Field(description="Gmail thread id to attach the draft to (empty = new thread).")
    ] = "",
) -> str:
    """Save a reply as a Gmail DRAFT (never sends). Returns the draft id."""
    draft_id = gmail.create_draft(to, subject, body, thread_id=thread_id)
    return f"Saved draft {draft_id} to {to}"


@mcp.tool(
    annotations=ToolAnnotations(
        title="Append tasks to tasks.md",
        readOnlyHint=False,
        destructiveHint=False,
        idempotentHint=False,
        openWorldHint=False,
    )
)
def append_tasks(
    items: Annotated[
        list[dict],
        Field(description="Tasks to append; each item is {text, deadline?}."),
    ],
    path: Annotated[str, Field(description="Target markdown file.")] = "tasks.md",
) -> str:
    """Append tasks to tasks.md. Each item: {text, deadline?}."""
    task_objs = [
        Task(text=i["text"], deadline=i.get("deadline")) for i in items if i.get("text")
    ]
    out = tasks_tool.write_tasks_md(task_objs, path)
    return f"Wrote {len(task_objs)} task(s) to {out}"


@mcp.tool(
    annotations=ToolAnnotations(
        title="Write triage report",
        readOnlyHint=False,
        destructiveHint=True,
        idempotentHint=True,
        openWorldHint=False,
    )
)
def write_report(
    markdown: Annotated[str, Field(description="Full report content in markdown.")],
    path: Annotated[str, Field(description="Output file path.")] = "triage-report.md",
) -> str:
    """Write the final triage report markdown to disk (overwrites any previous report)."""
    Path(path).write_text(markdown, encoding="utf-8")
    return f"Wrote report to {path}"


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
