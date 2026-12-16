---
title: "Resource use"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/resource-use.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Resource use."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-resource-use-2.md
---

# Resource use

> Source: https://www.agent-memory.dev/docs/resource-use.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Resource use.

> The processes and ports agentmemory runs, where it keeps data, what is known about memory use, and where it can be hosted.

## Processes

npx @agentmemory/agentmemory starts a Worker Compose daemon and then exits. The daemon keeps these processes running:
| Process | Job |
| - | - |
| iii engine (iii compose) | Owns the workers and routes calls between them |
| state worker | Stores all memory data, in a file or in Redis |
| http worker | Serves the REST API |
| agentmemory worker (Node.js) | Registers every mem::\* function, runs search and background jobs, and serves the viewer |
The MCP server is a separate short-lived process. Your agent starts it (npx @agentmemory/mcp) and it forwards calls to the REST API. Hooks are short-lived Node.js processes that the agent starts for each event.

## Ports

| Port | What | Bind address (native CLI) |
| - | - | - |
| 3111 | REST API and viewer events (SSE) | 127.0.0.1 |
| 3113 | Viewer | 127.0.0.1 by default |
| 49134 | Engine WebSocket, internal | 127.0.0.1 |
--port N moves all three: the viewer goes to N+2 and the engine to N+46023. --instance K uses port 3111 + K×100 and its own data subfolder. See [Troubleshooting](by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting.md).

## Where data lives

| Location | Contents |
| - | - |
| Data directory | state\_store.db (file backend: memories, sessions, and the saved vector index), generated Compose files (compose/), Compose lifecycle state (compose-state/), offline capture spool (capture-spool/) |
| ~/.agentmemory | .env, the generated secret, the pinned engine in bin/, connector backups, preferences, the standalone MCP fallback store (standalone.json) |
The default data directory depends on the system:
| System | Default data directory |
| - | - |
| macOS | ~/Library/Application Support/agentmemory |
| Linux | $XDG\_DATA\_HOME/agentmemory, or ~/.local/share/agentmemory |
| Windows | %APPDATA%\agentmemory |
state\_store.db is a folder, not a single file and not a SQLite database. The state worker writes one binary file there for each group of records. See [Storage backend](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).
--data-dir or AGENTMEMORY\_DATA\_DIR changes it. For the default instance, an existing ./data/state\_store.db in the current folder is reused only while the platform data directory holds no sessions or memories (with a one-time warning). Once the platform directory holds sessions or memories, it wins and each start warns that the legacy ./data store is ignored; pass --data-dir or set AGENTMEMORY\_DATA\_DIR to select the legacy one. With AGENTMEMORY\_STATE\_BACKEND=redis, memory data is in Redis instead of state\_store.db.
