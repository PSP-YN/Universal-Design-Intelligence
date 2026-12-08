#!/usr/bin/env python3
"""Read-only local MCP server for UDI's private design-research index."""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

try:
    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError
except ImportError as exc:  # Optional integration; base UDI has no MCP dependency.
    raise SystemExit(
        "UDI MCP adapter requires the optional official MCP SDK. "
        "Install it with: python3 -m pip install -r integrations/mcp/requirements.txt"
    ) from exc

from scripts import search_knowledge, udi_design

server = MCPServer("udi-design-intelligence")


def _validate_text(value: str, field: str, max_length: int = 2000) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ToolError(f"{field} must be a non-empty string")
    if len(value) > max_length:
        raise ToolError(f"{field} must be at most {max_length} characters")
    return value.strip()


@server.tool()
def search_udi_knowledge(query: str, limit: int = 8, source: str = "") -> dict[str, Any]:
    """Search the local private PDF/EPUB design corpus. Partial-term fallback is labelled lower confidence."""
    query = _validate_text(query, "query", 500)
    if source and len(source) > 160:
        raise ToolError("source filter must be at most 160 characters")
    bounded_limit = max(1, min(int(limit), 20))
    index_available = search_knowledge.DB.exists()
    # A clean clone intentionally has no private index. Treat that as an empty
    # result, not a tool crash; the user can build the private index locally.
    rows = search_knowledge.search_detailed(query, bounded_limit, source) if index_available else []
    return {
        "count": len(rows),
        "index_available": index_available,
        "results": [
            {"source": row["source"], "locator": row["locator"], "snippet": row["snippet"],
             "match_mode": row["match_mode"]}
            for row in rows
        ],
        "privacy": "Read-only snippets from the local index; no full book text or source files are returned.",
    }


@server.tool()
def build_udi_context(
    task: str,
    mode: str = "design",
    limit: int = 10,
    include_owner_profile: bool = False,
) -> dict[str, Any]:
    """Build a bounded, source-located UDI design context pack for a software task."""
    task = _validate_text(task, "task", 2000)
    if mode not in udi_design.MODES:
        raise ToolError(f"mode must be one of: {', '.join(udi_design.MODES)}")
    bounded_limit = max(1, min(int(limit), 20))
    topics = udi_design.selected_topics(task, mode)
    passages = (
        udi_design.retrieve_for_topics(task, bounded_limit, topics, strict=mode in {"audit", "critique", "implement"})
        if mode in {"design", "audit", "implement", "critique"}
        else udi_design.retrieve(task, bounded_limit)
    )
    notes = udi_design.select_research_notes(task, topics, mode)
    sections = [
        f"# UDI {mode.title()} Context",
        f"Task: {task}",
        udi_design.MODES[mode],
        "",
        "## Relevant source-synthesis notes",
    ]
    for name, content in notes:
        sections.extend([f"### {name}", content, ""])
    sections.append("## Relevant private-book evidence")
    for book, locator, snippet in passages:
        sections.append(f"- {book} — locator {locator}: {snippet}")
    if not passages:
        sections.append("- No local index matches. Rebuild with scripts/build_knowledge_index.py.")
    if include_owner_profile and udi_design.OWNER_PROFILE.exists():
        sections.extend(["", "## Owner profile (explicitly requested)", udi_design.OWNER_PROFILE.read_text(encoding="utf-8")])
    context = "\n\n".join(sections)
    return {
        "mode": mode,
        "topics": topics,
        "passage_count": len(passages),
        "note_count": len(notes),
        "context": context,
        "owner_profile_included": bool(include_owner_profile and udi_design.OWNER_PROFILE.exists()),
        "index_available": udi_design.DB.exists(),
    }


@server.tool()
def list_udi_topics() -> dict[str, list[str]]:
    """List the supported UDI design-research topic domains."""
    return {"topics": list(udi_design.TOPICS.keys())}


@server.resource("udi://status")
def udi_status() -> str:
    """Report local index and optional owner-profile availability without revealing their contents."""
    return (
        f"UDI local research index: {'available' if udi_design.DB.exists() else 'missing'}. "
        f"Owner profile: {'available (not exposed by default)' if udi_design.OWNER_PROFILE.exists() else 'not configured'}. "
        "This server is read-only and intended for local stdio use."
    )


def main() -> None:
    # MCPServer's default transport is stdio; stdout is reserved for protocol frames.
    server.run()


if __name__ == "__main__":
    main()
