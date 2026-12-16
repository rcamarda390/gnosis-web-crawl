---
title: "LLM Wiki v2: Decay and reinforcement"
category: research
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/research/llm-wiki-v2
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use LLM Wiki v2: Decay and reinforcement."
relates_to:
  - by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2.md
  - by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2-2.md
  - by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2-4.md
---

# LLM Wiki v2

> Source: https://www.agent-memory.dev/research/llm-wiki-v2 · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use LLM Wiki v2: Decay and reinforcement.

## [Decay and reinforcement](https://www.agent-memory.dev/research/llm-wiki-v2\#how-agentmemory-implements-it-decay-and-reinforcement)

The essay borrows Ebbinghaus: retention decays with time, and each review resets the curve. In agentmemory's decay tier, a semantic or procedural memory that has not been accessed for 30 days loses 10% of its strength, and another 10% for each further 30-day period, down to a floor of 0.1. Access resets the clock[\[6\] ](https://www.agent-memory.dev/research/llm-wiki-v2#ref-6).

Strength left in a memory that is never accessed

- 30 days90%
- 90 days73%
- 180 days53%
- 365 days28%

Fraction of a semantic or procedural memory's strength left after a number of idle days, from applyDecay with the default CONSOLIDATION_DECAY_DAYS of 30 (strength × 0.9 per full period, floor 0.1). Computed from the code, not measured on a store.

Supersession and forgetting run on a timer, hourly by default[\[8\] ](https://www.agent-memory.dev/research/llm-wiki-v2#ref-8). A memory past its forgetAfter date is deleted. Two current memories in the same scope that share a concept and are more than 90% identical by word overlap are treated as an update: the older one is marked as no longer latest and removed from the search indexes, but kept with an audit record. Observations older than 180 days with importance 2 or lower are deleted.

## [Recall](https://www.agent-memory.dev/research/llm-wiki-v2\#how-agentmemory-implements-it-recall)

The essay says index.md stops working past a few hundred pages and calls for real search. agentmemory fuses BM25, vector and graph rankings with reciprocal rank fusion, k = 60[\[9\] ](https://www.agent-memory.dev/research/llm-wiki-v2#ref-9). BM25 works with no API key; vectors need an embedding provider, local or remote. Recall takes a token budget and returns the top matches first, with references to what did not fit so the agent can expand them by id[\[10\] ](https://www.agent-memory.dev/research/llm-wiki-v2#ref-10).

## [Where the code does less than the essay](https://www.agent-memory.dev/research/llm-wiki-v2\#where-the-code-does-less-than-the-essay)

- Contradiction handling is lexical. The essay proposes picking the more likely claim from recency, authority and support. agentmemory supersedes the older of two near-identical memories by word overlap; it does not judge two differently worded claims that disagree.
- Decay is stepwise. Strength drops by a fixed factor per 30-day period instead of following a continuous curve per kind of fact, and an architecture decision decays at the same rate as a transient bug.
- With the default zero-LLM compression every observation gets importance 5, so the 180-day low-value rule only applies when LLM compression scores an observation 2 or lower.
- Consolidation, LLM relation extraction and LLM compression need a model. With no key, agentmemory is capture, synthetic compression, a heuristic graph, BM25 recall and auto-forget. That is a deliberate default, and it means the lifecycle in the essay is partly opt-in.
