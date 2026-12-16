---
title: "Viewer"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/viewer.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Viewer."
relates_to:
---

# Viewer

> Source: https://www.agent-memory.dev/docs/viewer.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Viewer.

> The dashboard on port 3113

The viewer ships in the binary and serves at http://localhost:3113.

If the viewer asks for a server secret, it keeps the secret in the current tab by default. On a trusted device, Remember on this device saves it in browser local storage. Select Forget saved secret to remove it. A rejected credential is cleared so you can enter a new one. For connection errors, check agentmemory status before changing credentials.

The agentmemory viewer showing the Memories tab with six saved memories, their types, strength, and project tags

The Memories tab in the viewer (v0.9.32)

The viewer shows what your agent remembered; its Health tab and agentmemory status report runtime health. iii 0.25 retired the bundled engine console. agentmemory console now prints migration guidance and the viewer URL without launching another service. See the [upgrade guide](https://github.com/rohitg00/agentmemory/blob/main/docs/upgrades/iii-0.25.md).

## Viewer (continued 1)

* One snapshot on connect (GET /agentmemory/viewer/snapshot, GET /agentmemory/counts), then live <entity>.created/updated/deleted events over authenticated SSE at GET /agentmemory/viewer/events on the REST port; no polling. When the stream drops, the viewer shows how old its numbers are, reconnects with backoff, and resyncs from a fresh snapshot
* 12 tabs in four groups: Memory (Memories, Lessons, Crystals, Graph), Work (Sessions, Actions, Replay), Insight (Activity, Profile), System (Health, Audit), plus the Overview dashboard, all with live counts and deep links (#memories/<id>, #sessions/<id>?obs=<id>, #graph/<id>, #health/consolidation)
* Health tab: the live version of GET /agentmemory/status, covering providers and circuit breaker, failing functions, search index save state, graph compaction progress, the capture inbox and spool, and the state backend, each problem paired with its fix
* Memory layers panel backed by GET /agentmemory/consolidation/status, showing the 4-tier pipeline with the real decay thresholds
* Memories: server-side search and filters, a detail panel with the version chain, a word diff, provenance links, copy buttons for the id/MCP call/curl command, edit (new version), forget, bulk forget and JSON export
* Sessions: an inline observation timeline with readable tool input and output, filters and paging
* Graph: searchable, with node detail showing relations and sources
* Keyboard shortcuts: / focuses search, ? opens help and the glossary, 1-9 and g plus a letter jump to a tab, Esc closes panels
* Mobile menu collapses the tab bar into a dropdown below a given width
* Cursor pagination and facets on memories, sessions and observations; GET /graph/node and GET /observations/locate back the deep links
