---
title: "agentmemory README: Standalone MCP"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: Standalone MCP."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-19.md
  - by-subject/agentmemory/general/agentmemory-readme-21.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: Standalone MCP.

## Standalone MCP

Run without the full server, for any MCP client. Either of these works:

```bash
npx -y @agentmemory/agentmemory@latest mcp   # canonical (always available)
npx -y @agentmemory/mcp                # shim package alias
```

Or add to your agent's MCP config:

Most agents (Cursor, Claude Desktop, Cline, Roo Code, Gemini CLI):
```json
{
  "mcpServers": {
    "agentmemory": {
      "command": "npx",
      "args": ["-y", "@agentmemory/mcp"],
      "env": {
        "AGENTMEMORY_URL": "http://localhost:3111"
      }
    }
  }
}
```

Merge the agentmemory entry into your host's existing mcpServers object rather than replacing the file. For sandboxed clients that can't reach the host's localhost, add "AGENTMEMORY_FORCE_PROXY": "1" to the env block and set AGENTMEMORY_URL to a route the sandbox can reach.

OpenCode (opencode.json):
```json
{
  "mcp": {
    "agentmemory": {
      "type": "local",
      "command": ["npx", "-y", "@agentmemory/mcp"],
      "enabled": true
    }
  },
  "plugin": ["./plugins/agentmemory-capture.ts"]
}
```

Copy the plugin file from the repo:
```bash
mkdir -p ~/.config/opencode/plugins
cp plugin/opencode/agentmemory-capture.ts ~/.config/opencode/plugins/
cp plugin/opencode/commands/*.md ~/.config/opencode/commands/
```

<h2 id="real-time-viewer"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-viewer.svg"><img src="assets/tags/section-viewer.svg" alt="Real-Time Viewer" height="32" /></picture></h2>

## Standalone MCP (cont. 1)

Auto-starts on port 3113. The viewer loads one snapshot when it connects (GET /agentmemory/viewer/snapshot) and then applies live events over SSE at /agentmemory/viewer/events on the REST worker: new memories, lessons, observations, audit entries, graph changes and health updates appear without polling or page reloads. The only other requests are the actions you click, "load more" pages and searches. When the stream drops, the viewer shows how old its numbers are, reconnects with backoff and resyncs from one snapshot.

- 12 tabs in four groups with live counts, deep links (#memories/<id>, #sessions/<id>?obs=<id>, #graph/<id>, #health/consolidation), keyboard shortcuts and a mobile menu.
- Memories: server-side search, filters by project, agent and type, a detail panel with the version chain and a word diff, provenance links, copy buttons for the id, the MCP call and a curl command, edit (a new version), forget with confirmation, bulk forget and JSON export.
- Sessions: an inline observation timeline with readable tool input and output, filters and paging, and the memories and lessons each session produced.
- Graph: search, node detail with relations and sources, a legend that does not rely on colour alone, and zoom controls.
- Health: the live version of GET /agentmemory/status. Every problem comes with its fix, plus the state backend, index save state, graph provenance compaction progress and a consolidation explainer with the real thresholds.
- Audit, Activity, Profile, Replay, Lessons, Actions and Crystals pages, each with an empty state that says what the section is, why it is empty and the command that fills it, and a ? glossary tooltip on every term and number.

```bash
open http://localhost:3113
```

## Standalone MCP (cont. 2)

The viewer server binds to 127.0.0.1 by default and attaches the server secret when it forwards requests to the REST API. On a non-loopback bind, the HTML shell remains public but every proxy request requires the bearer; the viewer prompts for it and stores it in session storage. Configure explicit host/origin allowlists and TLS before exposing a viewer. The REST-served /agentmemory/viewer endpoint follows the normal bearer-token rules and redirects browsers without a token to the viewer port. CSP headers use a per-response script nonce and disable inline handler attributes (script-src-attr 'none').

<h2 id="configuration"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-config.svg"><img src="assets/tags/section-config.svg" alt="Configuration" height="32" /></picture></h2>
