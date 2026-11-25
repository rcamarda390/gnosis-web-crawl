---
title: "agentmemory README: Key Capabilities"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: Key Capabilities."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-16.md
  - by-subject/agentmemory/general/agentmemory-readme-18.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: Key Capabilities.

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
| Team memory | Namespaced shared + private across team members |
| Citation provenance | Trace any memory back to source observations |
| Git snapshots | Version, rollback, and diff memory state |

The Claude bridge is opt-in: set CLAUDE_MEMORY_BRIDGE=true and CLAUDE_PROJECT_PATH to your project directory, then restart agentmemory. memory_claude_bridge_sync exports only the latest memories scoped to that project, excluding unscoped memories. The read direction continues to read existing MEMORY.md content.

## Key Capabilities (cont. 1)

Export creates MEMORY.md only when it is absent. Existing files are preserved, including previous generated exports and edits made by you or Claude Code. Identical content returns changed: false; different content returns an error. To regenerate deliberately, move the existing file to a backup location (or remove it if no longer needed), then run the tool again. See the bridge settings in [.env.example](https://github.com/rohitg00/agentmemory/blob/HEAD/.env.example).

<h2 id="search"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-search.svg"><img src="assets/tags/section-search.svg" alt="Search" height="32" /></picture></h2>

Triple-stream retrieval combining three signals:

| Stream | What it does | When |
|---|---|---|
| BM25 | Stemmed keyword matching with synonym expansion | Always on |
| Vector | Cosine similarity over dense embeddings | Embedding provider configured |
| Graph | Knowledge graph traversal via entity matching | Entities detected in query |

Fused with Reciprocal Rank Fusion (RRF, k=60) and session-diversified (max 3 results per session).

When a vector index is populated, mem::search (behind memory_recall) uses the hybrid BM25 + vector ranker. Without embeddings it uses BM25. smart-search can additionally fuse structural graph matches when graph data exists, including in keyless mode. Lesson recall runs on a dedicated in-memory BM25 index instead of scanning the whole corpus per query. Superseded memory versions are excluded from every recall path; the version chain keeps their history.

Filtered memory_recall expands its ranked candidate window until it fills the requested result limit, exhausts the candidate source, or reaches 1,000 candidates. This bound limits work for queries with many unrelated matches. Results can contain fewer items when qualifying records rank below that budget.
