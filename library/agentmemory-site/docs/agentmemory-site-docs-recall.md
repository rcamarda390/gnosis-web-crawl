---
title: "Recall"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/recall.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Recall."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-recall-2.md
---

# Recall

> Source: https://www.agent-memory.dev/docs/recall.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Recall.

> Choose a search layer, scope the results, and fit relevant memory into your context budget.
Start with a specific query and the same project identifier used to save the memory. The [project context guide](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-project-context.md) shows a complete MCP example; the [API quickstart](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-save-and-recall.md) verifies save and recall over HTTP.

## Choose what to retrieve

| Parameter | Use it to |
| - | - |
| targetLayer: "memory" | Retrieve durable decisions and facts |
| targetLayer: "observation" | Find raw session events |
| targetLayer: "all" | Search both layers; the default |
| project | Match the identifier stored on the memory or session. A memory with no project of its own and no session that resolves to a project is left out of project-filtered results |
| agentId | Narrow recall to an agent; "\*" reads across agents |
| limit | Cap the number of returned results |
Use memory\_recall through MCP or POST /agentmemory/search over HTTP. Both accept format (full, compact, or narrative) and an optional positive token\_budget.

## Keep context bounded

The token budget estimates returned content size. Inspect truncation and recovery metadata when a response is shortened; a trimmed result may omit the detail you need. Fetch a full memory by ID with GET /agentmemory/memories/:id, or use memory\_smart\_search / POST /agentmemory/smart-search with expandIds for progressive retrieval.
The smart-search endpoint is a separate compact-search interface. It accepts query, project, targetLayer, and limit, but not the format or token\_budget options of /search. When a project or agent filter leaves the first page short of limit, smart-search ranks once more over a wider candidate window, so scoped searches in a large store still fill the page.
Search results keep the type a memory was saved with. A memory saved with type: "fact" is returned with memoryType: "fact" in search and expand responses.

## How ranking works

Search combines BM25 keyword matches, vector similarity when embeddings are configured, and graph matches when the graph index is ready. Without embeddings, recall can still fuse BM25 with structural graph matches. If neither optional stream contributes, recall uses BM25 alone. Local embeddings require EMBEDDING\_PROVIDER=local; they are not enabled automatically. See [Embedding provider](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md).
Keyword search indexes the user's own prompt text and the retained final answer next to the compressed card, and splits Chinese, Japanese, and Korean text into words, so a query in the language you wrote in can find the record even when its summary is in English.
Reciprocal Rank Fusion (RRF, k=60) scores each item over the streams that matched it, with a small bonus when streams agree and deterministic ordering on ties. Ranking initially favors up to three observations per session, then backfills; saved memories are exempt. Normal search excludes superseded memory versions.
Graph enrichment uses bounded reads from the active graph index, not a full graph scan. AGENTMEMORY\_GRAPH\_BUDGET\_MS sets the shared time budget for optional graph work across search passes (500 ms by default, accepted range 100–10,000 ms); when it runs out, recall returns keyword and vector results without graph enrichment, and sets graph\_skipped: true on mem::search (POST /agentmemory/search) or graphSkipped: true on mem::smart-search (POST /agentmemory/smart-search). This is not an end-to-end search timeout. AGENTMEMORY\_GRAPH\_WEIGHT=0 skips graph retrieval. See [Graph enrichment budgets](https://github.com/rohitg00/agentmemory/blob/main/docs/reliability/graph-search-budget.md).
Lessons use a dedicated in-memory BM25 index with confidence and recency weighting. Use the lesson tools listed in the [MCP reference](by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools.md).
