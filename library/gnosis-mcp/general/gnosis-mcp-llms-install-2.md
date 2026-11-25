---
title: "Gnosis MCP — Installation Guide: Wire the client"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/llms-install.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Gnosis MCP — Installation Guide: Wire the client."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-llms-install.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-llms-install-3.md
---

# Gnosis MCP — Installation Guide

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/llms-install.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Gnosis MCP — Installation Guide: Wire the client.

## Wire the client

Installing the package is half an installation. The other half is a client that knows where the
binary is, and an agent that chooses to call it. setup does the first, doctor checks both.

```bash
gnosis-mcp setup                    # preview: what would be written, and where
gnosis-mcp setup --write            # apply, for every client detected on this machine
gnosis-mcp setup --client dsh --write
gnosis-mcp setup --list             # every client it knows about
gnosis-mcp doctor                   # is it wired, and has anything actually called it?
```

setup never writes without --write, and each block it installs is delimited by markers naming
the command that regenerates it — so re-running after an upgrade updates one region in place
instead of appending a second copy. Everything outside those markers is left byte-for-byte alone.

Two things it does that a pasted snippet cannot:

- It resolves the command for the machine you are on. gnosis-mcp is rarely where the README
  assumed: uv tool install puts a symlink in ~/.local/bin, a venv install is only reachable
  through its own bin, and a client spawns servers from a different working directory and a
  different PATH than your shell. setup writes the stable absolute path that exists here.
- It writes the rule that makes the agent use it. A mounted server whose tools the agent never
  prefers is the common, silent outcome. Where a client does not forward the server's own MCP
  instructions field, setup also writes a short rule into that client's always-loaded
  instruction file, so "search gnosis first" is part of the session rather than a hope.

## Wire the client (cont. 1)

| Client | Config it writes | Instruction file |
|---|---|---|
| Claude Code | ~/.claude.json (via claude mcp add-json when available) | — reads MCP instructions |
| DeepSeek Harness | $DSH_HOME/profiles/<profile>/cordis.patch.yml | $DSH_HOME/AGENTS.md |
| OpenAI Codex CLI | ~/.codex/config.toml (via codex mcp add when available) | ~/.codex/AGENTS.md |
| Gemini CLI | ~/.gemini/settings.json | ~/.gemini/GEMINI.md |
| Cursor | ~/.cursor/mcp.json | .cursor/rules/gnosis.mdc |
| VS Code (Copilot) | <user>/Code/User/mcp.json — key is servers, not mcpServers | — |
| Windsurf | ~/.codeium/windsurf/mcp_config.json | — |
| Cline | VS Code global storage cline_mcp_settings.json | — |
| Zed | ~/.config/zed/settings.json — context_servers, nested command; printed, not written | — |
| anything else | printed as a stdio entry (gnosis-mcp setup --client generic) | — |

Where a client ships its own mcp add command, setup runs it and does not touch the file
itself: their schema, their validation, their version. If that command exists but fails, setup
reports the failure instead of quietly writing a second config the vendor's tooling would
disagree with. --no-cli forces direct file edits.

The DeepSeek Harness row goes in the profile patch layer, not an agent preset, so every
session on every preset gets the tools. That layer reloads live — no restart needed after
setup --write. doctor additionally runs dsh --dump-config and reports whether the harness
still accepts the composed profile, which is the only check that catches a row the loader
rejects.

## Any other MCP client

Claude Code is not required. Any MCP client works — install the package, index your docs, then let
setup figure out the entry:

```bash
pip install gnosis-mcp
gnosis-mcp ingest ./docs/
gnosis-mcp setup --client generic     # prints the entry, with the right absolute path
```

```json
{
  "mcpServers": {
    "gnosis": {
      "command": "/home/you/.local/bin/gnosis-mcp",
      "args": ["serve"]
    }
  }
}
```

Add --write and a --client <name> from the table above to install it directly. Config file
locations for the clients that are not in that table are in
Path C below.

## Prerequisites

- Python 3.11 or later
- A folder of markdown files you want your AI agent to search

No database server required — SQLite works out of the box.
