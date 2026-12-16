---
title: "Inside AgentMemory: Reading large memory stores"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/how-it-works
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Inside AgentMemory: Reading large memory stores."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-how-it-works.md
  - by-subject/agentmemory-site/general/agentmemory-site-how-it-works-3.md
---

# Inside AgentMemory

> Source: https://www.agent-memory.dev/how-it-works · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Inside AgentMemory: Reading large memory stores.

## Reading large memory stores

AgentMemory reads keys first and loads records in pages. This keeps a large collection from exceeding a worker’s message limit.

Worker messages [#1634, #1636](https://github.com/rohitg00/agentmemory/pull/1636)

before 0.9.33

1. state::listwhole scope in one message
2. 16 MiB frameworker transport limit
3. payload_too_largea big store looked empty

0.9.33

1. state::list_keyskeys first, then records in pages
2. 64 MiB frame60 MiB payload guard below it
3. every recordscopes past 64 MiB keep working

1. v0.9.33

### More search candidates

Saved memories are no longer capped at three per search, and keyword and vector search each pass at least 40 candidates into fusion.
    [#1696](https://github.com/rohitg00/agentmemory/pull/1696)
2. v0.9.33

### Longer MCP timeouts

The MCP shim no longer cuts proxied calls off at 15 s. Its 190 s timeout leaves room for the server’s 180 s limit.
    [#1691](https://github.com/rohitg00/agentmemory/pull/1691)
3. v0.9.33

### Bounded reflection

Reflection reads lessons and crystals in pages and caps the evidence and insight it returns.
    [#1544](https://github.com/rohitg00/agentmemory/pull/1544)
4. v0.9.33

### Lean indexes

Evicted memories leave the keyword and vector indexes, and boot finds gaps in a partly embedded vector index.
    [#1601, #1687](https://github.com/rohitg00/agentmemory/pull/1601)
5. v0.9.31

### Incremental summaries

Summaries cover only what was captured since the last run. A session end with nothing new costs no LLM call.
    [changelog](https://github.com/rohitg00/agentmemory/blob/main/CHANGELOG.md)
6. v0.9.31

### Graph search timeout

Graph enrichment gets 500 ms. When it runs out, keyword and vector results return without it.
    [search budget](https://github.com/rohitg00/agentmemory/blob/main/docs/reliability/graph-search-budget.md)

Research

## Papers on AgentMemory and LLM Wiki v2

AgentMemory implements the design described in [LLM Wiki v2](https://gist.github.com/rohitg00/2067ab416f7bbe447c1977edaaa681e2). Each paper below names the project or the design it discusses.

1. Apr 2026arXiv 2604.12034

### [Memory as Metabolism: A Design for Companion Knowledge Systems](https://arxiv.org/abs/2604.12034)

Stefan Miteski

> This is the closest practitioner-level prior art to the governance profile this paper proposes.

on LLM Wiki v2
2. Apr 2026arXiv 2604.11364

### [The Missing Knowledge Layer in Cognitive Architectures for AI Agents](https://arxiv.org/abs/2604.11364)

Michaël Roynard

> Closest informal statement of the four-layer thesis.

on LLM Wiki v2
3. Apr 2026Zenodo 19545947

### [Managed Memory Is Still Not Governed State: Production Lessons from LLM Wiki v2](https://doi.org/10.5281/zenodo.19545947)

Peter Bell

> Karpathy’s original pattern gives compiled memory. LLM Wiki v2 gives managed memory.

on LLM Wiki v2
4. May 2026arXiv 2607.24759

### [Beyond Memory: A Templated Substrate for Heterogeneous Collaborative Knowledge Work with LLM Agents](https://arxiv.org/abs/2607.24759)

Priscila Saboia Moreira, Christopher R. Sweet

> LLM Wiki v2 (rohitg00, 2026) adds confidence scoring and explicit supersession of stale claims by higher-confidence successor pages.

on LLM Wiki v2
5. Jun 2026arXiv 2606.06240

### [TOKI: A Bitemporal Operator Algebra for Contradiction Resolution in LLM-Agent Persistent Memory](https://arxiv.org/abs/2606.06240)

Ziming Wang

Cites agentmemory v0.9.17 and names it as a future integration for testing the paper’s contradiction predicates.

on agentmemory

Install
