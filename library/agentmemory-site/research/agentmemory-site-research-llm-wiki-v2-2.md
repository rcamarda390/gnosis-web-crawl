---
title: "LLM Wiki v2: How agentmemory implements it"
category: research
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/research/llm-wiki-v2
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use LLM Wiki v2: How agentmemory implements it."
relates_to:
  - by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2.md
  - by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2-3.md
---

# LLM Wiki v2

> Source: https://www.agent-memory.dev/research/llm-wiki-v2 · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use LLM Wiki v2: How agentmemory implements it.

## [How agentmemory implements it](https://www.agent-memory.dev/research/llm-wiki-v2\#how-agentmemory-implements-it)

| Idea in the essay | agentmemory | Source |
| --- | --- | --- |
| Event-driven ingest | Lifecycle hooks post every prompt and tool call as an observation | src/hooks/ |
| Compression of raw sources | Zero-LLM synthetic compression by default; LLM compression opt-in | src/functions/compress-synthetic.ts |
| Consolidation tiers | Semantic, procedural, reflect and decay tiers; lessons with confidence | src/functions/consolidation-pipeline.ts, lessons.ts |
| Typed entity graph | Heuristic graph extraction from observations; LLM relation extraction opt-in | src/functions/graph.ts |
| Supersession and forgetting | Hourly auto-forget: expiry, near-duplicate supersession, stale low-value observations | src/functions/auto-forget.ts |
| Decay and reinforcement | Strength decays per 30 idle days; lesson confidence rises on reinforcement | consolidation-pipeline.ts, lessons.ts |
| Hybrid search | BM25, vectors and graph fused with reciprocal rank fusion | src/state/hybrid-search.ts |

Essay idea, agentmemory component and where it lives

## [Observations](https://www.agent-memory.dev/research/llm-wiki-v2\#how-agentmemory-implements-it-observations)

The wiki in the essay is fed by a person dropping in sources. agentmemory is fed by the agent's own lifecycle. The Claude Code plugin registers 12 hooks[\[4\] ](https://www.agent-memory.dev/research/llm-wiki-v2#ref-4), covering session start and end, each prompt, each tool call before and after, tool failures, subagents, compaction and task completion. Each event goes to the local server with a restart-safe id, or into an on-disk spool when the server is down. Nothing depends on the agent deciding to save something.

## [Compression](https://www.agent-memory.dev/research/llm-wiki-v2\#how-agentmemory-implements-it-compression)

Raw tool output is too large to keep in context and too noisy to search well. Since 0.8.8, observations are compressed by a synthetic, zero-LLM path by default, so capture costs no model tokens. Setting AGENTMEMORY_AUTO_COMPRESS=true switches to LLM compression for richer summaries, at the cost of tokens per tool call[\[5\] ](https://www.agent-memory.dev/research/llm-wiki-v2#ref-5).

## [Consolidated memories and lessons](https://www.agent-memory.dev/research/llm-wiki-v2\#how-agentmemory-implements-it-consolidated-memories-and-lessons)

The essay's tiers go from working memory to episodic, semantic and procedural. agentmemory's consolidation pipeline has a semantic tier that merges facts across sessions, a procedural tier that extracts workflows, a reflect tier that clusters facts into insights, and a decay tier[\[6\] ](https://www.agent-memory.dev/research/llm-wiki-v2#ref-6). It runs only when an LLM provider is configured, or when CONSOLIDATION_ENABLED forces it.

Lessons are the closest thing to the essay's confidence scores. A reinforced lesson moves 10% of the way to full confidence, so 0.5 becomes 0.55 and 0.9 becomes 0.91. A lesson that is not reinforced loses 0.05 confidence per week, never drops below 0.05, and is retired once it is at or below 0.1 with no reinforcements[\[7\] ](https://www.agent-memory.dev/research/llm-wiki-v2#ref-7).

## [The knowledge graph](https://www.agent-memory.dev/research/llm-wiki-v2\#how-agentmemory-implements-it-the-knowledge-graph)

agentmemory extracts graph nodes and edges from observations with heuristics, with no model involved, and keeps a retrieval index over them. With GRAPH_EXTRACTION_ENABLED=true and an LLM provider it also asks the model for entities and typed relations[\[11\] ](https://www.agent-memory.dev/research/llm-wiki-v2#ref-11). The graph is one of the three search streams, so a query can reach a record through a related entity that shares no keyword with it.
