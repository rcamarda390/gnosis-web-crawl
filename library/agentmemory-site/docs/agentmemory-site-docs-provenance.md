---
title: "Provenance"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/provenance.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Provenance."
relates_to:
---

# Provenance

> Source: https://www.agent-memory.dev/docs/provenance.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Provenance.

> Where every record came from
Every observation and memory carries an immutable origin block stamped at write time:
```json theme={"dark"}
{ "channel": "tool", "detail": "Bash", "capturedAt": "2026-08-15T12:00:00Z" }
```
Channels: user (typed by the user), agent (the agent runtime), tool (returned by a tool), import (transcripts and exports), shared (another agent).
Derived records inherit their source origin through compression, so content can always answer where it entered the system. This is the base for trust-aware retrieval: tool and import channels are exactly where untrusted content arrives.

## Per-agent scoping

Saves accept an agentId; recall filters by it across search, smart-search, and MCP. With AGENTMEMORY\_AGENT\_SCOPE=isolated the API refuses cross-agent reads rather than silently widening.
The stdio MCP server (npx @agentmemory/mcp) is a separate process from the agentmemory server. When you set AGENT\_ID in its environment, it sends that name with each call. The server picks the agent of a call in this order:
1. The agentId in the call. "\*" reads across all agents.
2. The server's own AGENT\_ID, when the server runs with AGENTMEMORY\_AGENT\_SCOPE=isolated.
3. The AGENT\_ID of the MCP server that made the call.
So on a shared server, each agent's saves carry its own name. An MCP server that itself runs with AGENTMEMORY\_AGENT\_SCOPE=isolated also filters recall, smart search, and the session list by its own agent. An isolated agentmemory server always uses its own agent.

## Graph provenance

Each knowledge graph node and edge records only its own observation ids, capped at 32 per node and per edge, so a hot node cannot grow without bound. Legacy graph scans are deferred at boot. To trim older records, explicitly call POST /agentmemory/graph/compact during maintenance. Pass scope (nodes, edges, history, or snapshot), offset, and limit to process record slices; follow nextOffset until it is null. Discovery still enumerates the selected index or history scope, so slicing does not eliminate its memory cost.
Observations also keep a bounded, sanitized copy of their source text, scrubbed the same way as every other write path, so replay and export can reconstruct what was captured without holding an unbounded original.
