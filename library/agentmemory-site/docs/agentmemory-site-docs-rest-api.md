---
title: "REST API"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/rest-api.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use REST API."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-rest-api-2.md
---

# REST API

> Source: https://www.agent-memory.dev/docs/rest-api.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use REST API.

> The HTTP surface on port 3111

All routes live under /agentmemory/* on port 3111 of the server you run. agent-memory.dev does not host the API. The [OpenAPI spec](https://www.agent-memory.dev/openapi.json) is generated from the route registrations in the source and lists every route with its fields.

The pages in this tab document the routes most integrations need:

> [card] [Save a memory](by-subject/agentmemory-site/docs/agentmemory-site-docs-api-reference-memories-remember.md)
>
> POST /agentmemory/remember

> [card] [Search memory](by-subject/agentmemory-site/docs/agentmemory-site-docs-api-reference-search-search.md)
>
> POST /agentmemory/search

> [card] [Record an observation](by-subject/agentmemory-site/docs/agentmemory-site-docs-api-reference-sessions-observe.md)
>
> POST /agentmemory/observe

The route families:

## REST API (continued 1)

| Family | Routes | Purpose |
| - | - | - |
| Health | livez, health, config/flags, status | Liveness, subsystem health, active feature flags, and one consolidated status report |
| Capture | capture, capture/retry, capture/drain | Capture inbox and dead letters, retry failed writes, drain the offline hook spool |
| Sessions | session/start, session/end, sessions, summarize, session/commit, session/by-commit, commits | Session lifecycle, summaries, and git commit linking |
| Observe | observe, observations, observations/locate, context, compress-file, compression, compression/retry, file-context, enrich | Ingest hook events, list and locate observations, inject context, compress files |
| Memories | remember, memories, memories/:id, semantic, procedural, evolve, migrate, evict | Save and read memories across tiers, version evolution, migration |
| Search | search, smart-search, timeline, profile, patterns, vision-search, vision-embed, relations | Keyword, hybrid, temporal, visual, and relational recall |
| Lessons | lessons, lessons/search, lessons/strengthen, lessons/delete, generate-rules | Save, recall, reinforce, and retire lessons |
| Slots | slots, slot, slot/append, slot/replace, slot/reflect | Editable size-limited memory units |
| Actions | actions, actions/update, actions/get, actions/edges, frontier, next, leases/*, routines/*, signals/*, checkpoints/*, sentinels/*, sketches/*, facets/* | The coordination layer: work items, dependencies, leases, messaging, gates |
| Crystals and replay | crystals/create, crystals, crystals/auto, replay/load, replay/sessions, replay/import-jsonl, flow/compress | Compress finished work into digests, import and replay transcripts |

## REST API (continued 2)

| Family | Routes | Purpose |
| - | - | - |
| Graph | graph/query, graph/stats, graph/index, graph/index/migrate, graph/index/resume, graph/node, graph/extract, graph/build, graph/reset, graph/snapshot-rebuild, graph/compact, graph/import-graphify, reflect, insights, insights/search | Knowledge graph, provenance compaction, and synthesized insights |
| Team and mesh | team/share, team/feed, team/profile, mesh/peers, mesh/sync, mesh/receive, mesh/export | Team feed within one instance, peer sync across instances |
| Governance | forget, auto-forget, governance/memories, governance/bulk-delete, audit, verify, cascade-update, consolidate, consolidate-pipeline, consolidation/status | Deletion with audit trail, TTL sweeps, provenance verification, consolidation status |
| Export and import | export, import, obsidian/export, claude-bridge/read, claude-bridge/sync, snapshots, snapshot/create, snapshot/restore | Full-state JSON, Obsidian vault, Claude Code bridge, git snapshots |
| Misc | branch/detect, branch/worktrees, branch/sessions, diagnostics, diagnostics/heal, diagnostics/followup, viewer | Branch awareness, self-diagnosis and healing, viewer redirect |
| Viewer streaming | viewer/events, viewer/snapshot, counts | Authenticated SSE plus snapshots and counts; see [real-time viewer](by-subject/agentmemory-site/docs/agentmemory-site-docs-viewer.md) |
| MCP | mcp, mcp/tools, mcp/call, mcp/resources, mcp/resources/read, mcp/prompts, mcp/prompts/get | mcp is MCP over Streamable HTTP; the published stdio shim uses the tool list and call wrappers. See [Connect by URL](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-other-mcp-clients.md) |
