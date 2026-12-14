---
title: "agentmemory README: Key Capabilities"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Key Capabilities."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-19.md
  - by-subject/agentmemory/general/agentmemory-readme-21.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Key Capabilities.

## Key Capabilities

| Capability | Description |
|---|---|
| Automatic capture | Supported session and tool events recorded by native integrations |
| Semantic search | BM25 + vector + knowledge graph with RRF fusion |
| Memory evolution | Versioning, supersession, relationship graphs |
| Recall hygiene | Superseded memory versions leave the search indexes; the version chain in KV keeps full history |
| Near-duplicate hints | Saves report an advisory similarTo match when new content closely resembles an existing memory |
| Per-agent scoping | agentId threads through save and recall across REST, MCP, and the search index, in shared or isolated mode |
| Write-time provenance | Every observation and memory carries an immutable origin channel (user, agent, tool, import, or shared) stamped at capture, save, and import |
| Auto-forgetting | TTL expiry, contradiction detection, importance eviction |
| Privacy first | API keys, secrets, <private> tags stripped before storage |
| Self-healing | Circuit breaker, provider fallback chain, health monitoring |
| Claude bridge | Read MEMORY.md and export project memories without replacing existing files |
| Knowledge graph | Entity extraction + BFS traversal |
| Team memory | [Workspace token grants](by-subject/agentmemory/docs/agentmemory-docs-workspaces.md) separate personal records from team records and scheduled jobs |
| Citation provenance | Trace any memory back to source observations |
| Git snapshots | Version, rollback, and diff memory state |

The Claude bridge is opt-in: set CLAUDE_MEMORY_BRIDGE=true and CLAUDE_PROJECT_PATH to your project directory, then restart agentmemory. memory_claude_bridge_sync exports only the latest memories scoped to that project, excluding unscoped memories. The read direction continues to read existing MEMORY.md content.

## Key Capabilities (cont. 1)

Export creates MEMORY.md only when it is absent. Existing files are preserved, including previous generated exports and edits made by you or Claude Code. Identical content returns changed: false; different content returns an error. To regenerate deliberately, move the existing file to a backup location (or remove it if no longer needed), then run the tool again. See the bridge settings in [.env.example](https://github.com/rohitg00/agentmemory/blob/v0.9.36/.env.example).

<h2 id="search"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-search.svg"><img src="assets/tags/section-search.svg" alt="Search" height="32" /></picture></h2>

Triple-stream retrieval combining three signals:

| Stream | What it does | When |
|---|---|---|
| BM25 | Stemmed keyword matching with synonym expansion | Always on |
| Vector | Cosine similarity over dense embeddings | Embedding provider configured |
| Graph | Knowledge graph traversal via entity matching or expansion from vector hits | A usable graph index exists and graph weight is nonzero |

Fused with Reciprocal Rank Fusion (RRF, k=60). Ranking initially prefers up to 3 observations per session, then backfills from the remaining results; saved memories are exempt.

mem::search (behind memory_recall) and smart-search both use the hybrid ranker. Without embeddings they can still fuse BM25 with structural graph matches; when neither optional stream contributes, results come from BM25. Lesson recall runs on a dedicated in-memory BM25 index instead of scanning the whole corpus per query. Superseded memory versions are excluded from recall; the version chain keeps their history.
