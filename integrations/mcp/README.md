# UDI local MCP server

The optional MCP adapter exposes UDI's private design corpus and context builder to compatible AI hosts over **stdio**. It uses the official Model Context Protocol Python SDK v2, pinned to 2.3.0. The adapter is read-only: it can search snippets, list topic domains and build a bounded design context pack. It cannot modify the corpus, read arbitrary files, run shell commands or access the network.

## Install

Python 3.11 or newer is required by the official SDK.

```bash
cd /absolute/path/to/Universal-Design-Intelligence
python3 -m venv .venv-udi-mcp
.venv-udi-mcp/bin/python -m pip install -r integrations/mcp/requirements.txt
```

The adapter can start without the private index (search returns an explicit empty result). Build the private local research index to enable corpus search:

```bash
python3 scripts/build_knowledge_index.py
```

## Run directly

```bash
.venv-udi-mcp/bin/python scripts/udi_mcp.py
```

The process waits for MCP stdio messages. It does not start an HTTP listener. Stop it through the MCP host or with Ctrl+C when running manually. Keep stdout reserved for protocol messages; diagnostics belong on stderr.

## Connect an MCP host

Add a server entry to the host's MCP configuration. Replace the absolute paths with the paths on your machine:

```json
{
  "mcpServers": {
    "udi-design-intelligence": {
      "command": "/absolute/path/to/Universal-Design-Intelligence/.venv-udi-mcp/bin/python",
      "args": [
        "/absolute/path/to/Universal-Design-Intelligence/scripts/udi_mcp.py"
      ]
    }
  }
}
```

Restart or reload the MCP host and confirm that it lists the tools below.

## Tools

| Tool | Purpose | Limits |
|---|---|---|
| `search_udi_knowledge` | Search source-located snippets in the private SQLite FTS5 index | Query ≤500 chars; up to 20 results |
| `build_udi_context` | Build a research-backed prompt/context pack for a software design task | Task ≤2,000 chars; up to 20 passages; owner profile excluded by default |
| `list_udi_topics` | List supported research domains | Fixed topic list |

Resource: `udi://status` reports whether the private index and optional owner profile exist without exposing their contents.

## Privacy and safety boundary

- Use local stdio only. Do not expose this process through a public HTTP endpoint.
- The private book files, extracted text, SQLite database and owner profile remain local and gitignored.
- Search returns short snippets with source/locator metadata, not full books or files.
- `build_udi_context` never includes the owner profile unless the caller explicitly sets `include_owner_profile=true`.
- Tool input is length-bounded and result counts are clamped.
- The adapter has no write tools, filesystem browser, arbitrary command execution, network fetch or remote authentication layer.
- A stdio server inherits the permissions of the process that launches it. Run it as the ordinary user, not with elevated privileges.

## Test

The optional SDK is not required by the base UDI Python suite. With the venv installed, run:

```bash
.venv-udi-mcp/bin/python -m unittest scripts.tests.test_udi_mcp -v
```

The tests use the SDK's in-memory `Client(server)` transport, so they do not open a network port.
