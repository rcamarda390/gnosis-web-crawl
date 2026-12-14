---
title: "agentmemory README: MCP over Streamable HTTP"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: MCP over Streamable HTTP."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-23.md
  - by-subject/agentmemory/general/agentmemory-readme-25.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: MCP over Streamable HTTP.

## MCP over Streamable HTTP

The running server also speaks MCP at http://localhost:3111/agentmemory/mcp. A client that supports the Streamable HTTP transport connects to that URL and does not need the npx shim process.

```bash
claude mcp add --transport http agentmemory http://localhost:3111/agentmemory/mcp \
  --header "Authorization: Bearer <secret>"
```

For a host that reads a config file, the shape depends on the host. Most take a URL and headers:

```json
{
  "mcpServers": {
    "agentmemory": {
      "type": "http",
      "url": "http://localhost:3111/agentmemory/mcp",
      "headers": { "Authorization": "Bearer <secret>" }
    }
  }
}
```

<secret> is the value of AGENTMEMORY_SECRET, or the generated secret in ~/.agentmemory/secret.

- The path accepts POST and returns 405 for GET and DELETE. It serves the daemon's tools, resources and prompts. Its tool list respects AGENTMEMORY_TOOLS and the same slot gating as the daemon-backed stdio shim.
- It accepts both protocol generations on the same path: the stateless requests of MCP revision 2026-07-28 (including server/discover), and the initialize handshake of revisions 2025-03-26 to 2025-11-25. JSON-RPC batches are accepted only from 2025-03-26 clients, the one revision that allows them. The server keeps no MCP session, issues no session id and opens no server-to-client stream, so any worker can answer any request.
- It uses the bearer secret and the Origin check of the REST API. A browser-based client needs its origin in VIEWER_ALLOWED_ORIGINS; agentmemory start also adds those origins to the HTTP worker's CORS allowlist. In the Docker image, put the origin in both VIEWER_ALLOWED_ORIGINS and REST_ALLOWED_ORIGINS.
- Keep the stdio shim for a host that supports only stdio, or that cannot send an Authorization header.

<h2 id="real-time-viewer"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-viewer.svg"><img src="assets/tags/section-viewer.svg" alt="Real-Time Viewer" height="32" /></picture></h2>

## MCP over Streamable HTTP (cont. 1)

Auto-starts on port 3113. The viewer loads one snapshot when it connects (GET /agentmemory/viewer/snapshot) and then applies live events over SSE at /agentmemory/viewer/events on the REST worker: new memories, lessons, observations, audit entries, graph changes and health updates appear without polling or page reloads. The only other requests are the actions you click, "load more" pages and searches. When the stream drops, the viewer shows how old its numbers are, reconnects with backoff and resyncs from one snapshot.

- 12 tabs in four groups with live counts, deep links (#memories/<id>, #sessions/<id>?obs=<id>, #graph/<id>, #health/consolidation), keyboard shortcuts and a mobile menu.
- Memories: server-side search, filters by project, agent and type, a detail panel with the version chain and a word diff, provenance links, copy buttons for the id, the MCP call and a curl command, edit (a new version), forget with confirmation, bulk forget and JSON export.
- Sessions: an inline observation timeline with readable tool input and output, filters and paging, and the memories and lessons each session produced.
- Graph: search, node detail with relations and sources, a legend that does not rely on colour alone, and zoom controls.
- Health: the live version of GET /agentmemory/status. Every problem comes with its fix, plus the state backend, index save state, graph provenance compaction progress and a consolidation explainer with the real thresholds.
- Audit, Activity and Profile show recorded operations, recent changes and project context. Replay follows an individual session.

## Memories

Use memory_save for a decision you want to find again. The available types are pattern, preference, architecture, bug, workflow and fact. To find only saved decisions, set targetLayer: "memory" on [recall](by-subject/agentmemory/docs/agentmemory-docs-recall.md). Check the version history when a decision changes.
