---
title: "How it works"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/how-it-works.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use How it works."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-how-it-works-2.md
---

# How it works

> Source: https://www.agent-memory.dev/docs/how-it-works.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use How it works.

> The engine, memory worker, and viewer behind agentmemory capture, hybrid recall, keyless graph extraction, and session distillation.
Worker Compose supervises the iii 0.25.1 engine, the state and HTTP registry workers, and an AgentMemory worker that registers every mem::\* function and serves the viewer. Agent integrations talk to the REST surface or the MCP server; both dispatch to the same worker functions.
Agents reach the HTTP worker on port 3111 through plugins and hooks, MCP, or REST. Worker Compose runs the iii engine with the HTTP worker, the memory worker that registers the mem functions, and the state worker, a key-value store that is file-based or Redis. The search index is BM25 plus optional vectors. The viewer runs on port 3113. LLM and embedding providers are optional and off by default.
The function-level flow:
```mermaid theme={"dark"}
flowchart LR
subgraph agents [Agent integrations]
hooks[Hooks
Claude Code, OpenCode, Codex, Droid...]
mcp[MCP clients
Cursor, Gemini CLI, Zed...]
end
subgraph runtime [Worker Compose runtime]
engine[iii engine :49134]
rest[HTTP worker :3111
api::\*]
state[(State worker
state\_store.db)]
subgraph worker [AgentMemory worker]
inbox[Capture inbox]
observe[mem::observe
synthetic observation]
compress[Optional LLM compression]
search[mem::search
mem::smart-search]
remember[mem::remember]
lessons[mem::lesson-save
mem::lesson-recall]
idx[[BM25 + optional vectors]]
graphidx[[Graph retrieval index]]
events[Authenticated SSE
viewer/events]
viewer[Viewer :3113]
end
end
hooks -->|POST /agentmemory/observe| rest
mcp -->|Daemon-backed tools| rest
rest --> engine
engine --> inbox --> observe --> idx
engine --> remember --> idx
engine --> search --> idx
search --> graphidx
engine --> lessons
inbox --> state
observe --> state
remember --> state
observe -.-> compress --> idx
observe --> events --> rest
viewer -->|proxied /agentmemory/\*| rest
```

## How it works (continued 1)

All records are kept in a key-value store on your machine: a file-based store by default, or Redis. agentmemory does not use SQLite or another SQL database. See [Where data lives](by-subject/agentmemory-site/docs/agentmemory-site-docs-resource-use.md).

## Capture

Supported prompt and tool events reach POST /agentmemory/observe with a stable id. The daemon applies privacy filtering and records the event in the capture inbox before storing an observation. A replay of the same event id within the dedup window is answered as a duplicate. If delivery fails with a retryable error, supported hooks keep a copy in a bounded local offline spool. See [Capture path](by-subject/agentmemory-site/docs/agentmemory-site-docs-durability.md) for the retry and persistence boundaries.
mem::observe stamps session, project, agent id, and origin, then stores a synthetic observation with a heuristic title, files, and narrative. It indexes the observation in BM25 and adds vectors when an embedding provider is active. The viewer receives updates over authenticated SSE. With an active LLM provider and AGENTMEMORY\_AUTO\_COMPRESS=true, mem::compress can enrich the observation after capture. The [pending vector log](by-subject/agentmemory-site/docs/agentmemory-site-docs-durability.md) allows replay of persisted changes without another embedding call.

## Recall

mem::search and mem::smart-search fuse BM25 keyword matches, vector similarity when embeddings are configured, and results from a usable graph index. Graph matches can come from query entities or expansion from vector hits. See [How ranking works](by-subject/agentmemory-site/docs/agentmemory-site-docs-recall.md) for fusion, session diversity, and the graph budget.
When shared-hook context injection is on (AGENTMEMORY\_INJECT\_CONTEXT=true in the host environment or [configuration file](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md)), mem::context gathers pinned slots if enabled, the project profile, lessons, and summaries or important observations from recent sessions in the same project. It sorts the blocks by recency and skips whole blocks that do not fit the token budget (TOKEN\_BUDGET, default 2000).
