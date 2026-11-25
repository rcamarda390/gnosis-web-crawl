---
title: "Gnosis MCP — Installation Guide: Platforms"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/llms-install.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Gnosis MCP — Installation Guide: Platforms."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-llms-install.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-llms-install-2.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-llms-install-4.md
---

# Gnosis MCP — Installation Guide

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/llms-install.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Gnosis MCP — Installation Guide: Platforms.

## Platforms

| Platform | Install | Database | Notes |
|---|---|---|---|
| Linux / macOS | pip install 'gnosis-mcp[embeddings,web]', or uv tool install | ~/.local/share/gnosis-mcp/docs.db | Docker, systemd and the reverse-proxy recipes in [docs/deployment.md](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-deployment.md) assume Linux. |
| Windows (native) | winget install astral-sh.uv, then uv tool install 'gnosis-mcp[embeddings,web]' — plain pip install works too | %USERPROFILE%\.local\share\gnosis-mcp\docs.db | Before ingesting, run the FTS5 probe from step 3 of the checklist: keyword search needs SQLite FTS5, which is compiled into the Python build rather than guaranteed by it. pip/uv install console scripts as .exe shims under %USERPROFILE%\.local\bin, so point your MCP client at the full path to gnosis-mcp.exe instead of relying on PATH inheritance. |
| Windows via WSL2 | Same as Linux, inside WSL | Inside the WSL filesystem | The simplest route to Docker or systemd from Windows — localhost forwarding means a Windows client reaches http://127.0.0.1:8000/mcp. Index docs that live in the Linux filesystem. |
| Remote server / VM | Same as Linux, on the host | On the host | Serve over HTTP and connect to the host's address (below). Set GNOSIS_MCP_API_KEY whenever the network is not trusted. |

## Windows: worked MCP server entry

Stdio, with the full path to the .exe (backslashes doubled for JSON):

```json
{
  "mcpServers": {
    "gnosis": {
      "command": "C:\\Users\\you\\.local\\bin\\gnosis-mcp.exe",
      "args": ["serve"]
    }
  }
}
```

## Remote / WSL / VM: HTTP transport

Start the server on the machine that holds the database:

```bash
gnosis-mcp serve --transport streamable-http --host 0.0.0.0 --port 8000
```

Then point the client at it — 127.0.0.1 from a Windows client under WSL2 (localhost forwarding),
or the host's address from anywhere else:

```json
{
  "mcpServers": {
    "gnosis": {
      "type": "url",
      "url": "http://127.0.0.1:8000/mcp"
    }
  }
}
```

Set GNOSIS_MCP_API_KEY on the server for any non-loopback exposure — see the security checklist in
[docs/deployment.md](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-deployment.md).

## Path A — Claude Code plugin (recommended)

If you use Claude Code, this is the one-command install. Gets you the MCP server plus 5 subagents, 8 slash commands, and a session-start health check.

```bash
# Install the Python package first
pip install 'gnosis-mcp[embeddings,web]'

# Tell Claude Code about this marketplace, then install the plugin
claude plugin marketplace add nicholasglazer/gnosis-mcp
claude plugin install gnosis

# Index your docs
gnosis-mcp ingest ./docs/ --embed
```

Restart Claude Code. You now have:

| Component | What you get |
|---|---|
| MCP server | gnosis-mcp serve — auto-configured, search tools available in every chat |
| /gnosis:setup | First-time wizard: install → init-db → ingest → wire your editor |
| /gnosis:ingest | Bulk ingest (files, git history, web crawl) + re-ingest + prune |
| /gnosis:search | Keyword / hybrid / git-history search, formatted output |
| /gnosis:manage | Single-file CRUD (add, delete, update metadata, related) |
| /gnosis:tune | Chunk-size sweep against your own golden queries |
| /gnosis:eval | Single-shot retrieval quality check with baseline tracking |
| /gnosis:context | Usage-weighted topic primer for session startup |
| /gnosis:status | Connectivity, schema, corpus health diagnostic |
| 5 agents | doc-explorer, doc-keeper, corpus-sync, context-loader, doc-reviewer |
| Session hook | Checks DB connectivity on session start — warns loudly if unreachable |
