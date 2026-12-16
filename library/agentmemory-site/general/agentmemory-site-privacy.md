---
title: "Privacy"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/privacy
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Privacy."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-privacy-2.md
---

# Privacy

> Source: https://www.agent-memory.dev/privacy · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Privacy.

_Last updated: 13 December 2026._ This policy covers the agentmemory server, its plugins for coding agents such as the Claude Code plugin, and its MCP server.

## [What agentmemory records](https://www.agent-memory.dev/privacy\#what-agentmemory-records)

When you install an agentmemory plugin with hooks, the hooks send these events to the agentmemory server on your machine:

- each prompt you submit, and prompts recovered from the session transcript when a session ends
- the name, input and output of each tool call, and the error when a call fails, including results that other connectors and MCP servers return
- the final reply of the assistant and of each subagent, up to 4,000 characters
- session start and end, subagent start, notifications and completed tasks, with the working directory

It also stores the memories, lessons and other records that you or your agent save with its tools. Before storage, <private> blocks and common secret formats, such as API keys, tokens and private keys, are replaced with redaction markers.

## [Where it is kept](https://www.agent-memory.dev/privacy\#where-it-is-kept)

Records are saved in a data folder on your machine:

- macOS: ~/Library/Application Support/agentmemory
- Linux: ~/.local/share/agentmemory, or $XDG_DATA_HOME/agentmemory
- Windows: %APPDATA%\agentmemory

You can choose another folder with --data-dir or AGENTMEMORY_DATA_DIR. Settings live in ~/.agentmemory/.env. If the server is not running, hook events wait in thecapture-spool folder inside the data folder and are sent when the server comes back. The spool holds at most 5 MiB and drops events older than 7 days. Diagnostic traces are written to theobservability folder inside the data folder and stay on your machine.

If you configure a Redis state backend, records are stored on that Redis server instead of the local folder.

## [How long it is kept](https://www.agent-memory.dev/privacy\#how-long-it-is-kept)

Records are kept until you delete them. Each session keeps at most 500 observations by default. Memories that carry an expiry date are deleted automatically after that date. The audit log is kept until you delete it, unless you set AGENTMEMORY_AUDIT_RETENTION_MONTHS.
