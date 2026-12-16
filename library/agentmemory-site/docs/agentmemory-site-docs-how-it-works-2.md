---
title: "How it works: Recall"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/how-it-works.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use How it works: Recall."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-how-it-works.md
---

# How it works

> Source: https://www.agent-memory.dev/docs/how-it-works.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use How it works: Recall.

## Recall

mem::search and mem::smart-search fuse BM25 keyword matches, vector similarity when embeddings are configured, and results from a usable graph index. Graph matches can come from query entities or expansion from vector hits. See [How ranking works](by-subject/agentmemory-site/docs/agentmemory-site-docs-recall.md) for fusion, session diversity, and the graph budget.

When shared-hook context injection is on (AGENTMEMORY_INJECT_CONTEXT=true in the host environment or [configuration file](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md)), mem::context gathers pinned slots if enabled, the project profile, lessons, and summaries or important observations from recent sessions in the same project. It sorts the blocks by recency and skips whole blocks that do not fit the token budget (TOKEN_BUDGET, default 2000).

## Distillation

Session end triggers the slow path:

```mermaid theme={"dark"}
flowchart TD
  stop[session/end] --> ev[event::session::stopped]
  ev --> summarize[mem::summarize]
  summarize -->|Summary not marked unchanged| fanout{Session follow-up}
  fanout -->|Consolidation enabled and due| consolidate[Consolidation and automatic crystals]
  fanout -->|Reflection enabled| reflect[mem::slot-reflect]
  fanout -->|Compressed observations available| graphx[Structural graph extraction]
  graphx -.->|Enabled with an LLM provider| typed[Typed relations]
```

Consolidation and automatic crystals run when consolidation is enabled and its cooldown permits. The structural graph pass needs no LLM: it turns files and concepts into nodes and links co-occurrences within an observation as related_to edges. GRAPH_EXTRACTION_ENABLED=true plus an active LLM provider adds a pass for typed relations. Each node and edge keeps at most 32 source observation ids; older records can be trimmed explicitly during [graph maintenance](by-subject/agentmemory-site/docs/agentmemory-site-docs-provenance.md). Crystals outlive their raw observations, which retention sweeps eventually prune.

## Session status

Each session has one of three statuses.

| Status | Meaning |
| - | - |
| active | The session is open. New observations can arrive |
| completed | The agent host reported the end of the session, and agentmemory closed it |
| abandoned | No end was reported, and the session had no activity for AGENTMEMORY_SESSION_SWEEP_STALE_HOURS (default 24). The hourly sweep sets this status |

An abandoned session is not deleted and loses no data. If it has observations, agentmemory runs the same end-of-session steps for it when the sweep closes it. New activity on the session sets it back to active. Some hosts report the end of a session only in special cases, so their sessions go from active to abandoned; this is expected. The [OpenCode](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-opencode.md) page has an example. Set AGENTMEMORY_SESSION_SWEEP_ENABLED=false to turn the sweep off.

## Runtime surfaces

| Port | Surface |
| - | - |
| 3111 | REST API, Streamable HTTP MCP at /agentmemory/mcp, and authenticated SSE at /agentmemory/viewer/events |
| 3113 | Viewer (proxies REST, serves the dashboard) |
| 49134 | Engine WebSocket the worker registers against (internal) |

The worker function families are listed in the [REST API reference](by-subject/agentmemory-site/docs/agentmemory-site-docs-rest-api.md) and the [MCP tool reference](by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools.md).
