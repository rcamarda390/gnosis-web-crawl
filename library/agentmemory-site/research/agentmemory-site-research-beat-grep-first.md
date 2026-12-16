---
title: "Beat grep first"
category: research
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/research/beat-grep-first
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Beat grep first."
relates_to:
  - by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first-2.md
---

# Beat grep first

> Source: https://www.agent-memory.dev/research/beat-grep-first · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Beat grep first.

A memory layer for coding agents earns its place only where it beats searching the raw transcripts; here is where agentmemory does, where it does not, and why the biggest remaining loss is not retrieval.

On this page

01. [Grep reads everything, and that is the cost](by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first.md)
02. [Where agentmemory wins](by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first.md)
03. [Where it does not](by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first.md)
04. [Retrieval is no longer the bottleneck](by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first.md)
05. [What this means for agentmemory](by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first.md)
06. [How we measured](by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first.md)
07. [Limits](by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first.md)
08. [Reproduce this](by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first.md)
09. [References](by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first.md)
10. [Cite this article](by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first.md)

Every coding agent already has a memory system: grep over the files and the transcripts. It is free, it needs no setup, and on exact names it is very good. A memory layer that cannot beat it should not be in the loop, because it adds a process, a store and a place for things to go wrong.

So we measure agentmemory against grep first, on the same inputs, and we publish the cases where grep wins. This post goes through those numbers. All of them are already in the repository, with receipts.

## [Grep reads everything, and that is the cost](https://www.agent-memory.dev/research/beat-grep-first\#grep-reads-everything-and-that-is-the-cost)

Grep has no ranking budget. To use it as memory, an agent loads whatever matches, and on a real store that is most of the history. In the v0.6.0 experiment, a fixture of 240 observations from 30 sessions with 20 labelled queries, loading every match cost 19,462 tokens per query. agentmemory's BM25 index returned its top results in 1,571 tokens[\[1\] ](https://www.agent-memory.dev/research/beat-grep-first#ref-1).

Tokens per query on the v0.6.0 fixture

- Grep, all matches19,462 tokens
- agentmemory BM251,571 tokens

240 observations, 30 sessions, 20 labelled queries. Grep loads every match; BM25 returns ranked results. From benchmark/REAL-EMBEDDINGS.md; fixture-specific, not a per-session guarantee.

Fewer tokens only matter if the right evidence is still in them. On the same fixture, recall@10 was 55.8% for grep, 55.9% for BM25 alone, and 64.1% with local MiniLM embeddings added. Vectors helped most on queries phrased differently from the record, such as "database performance optimization", which went from 0% to 40% recall@10[\[1\] ](https://www.agent-memory.dev/research/beat-grep-first#ref-1). That experiment is old and small, so we treat it as a direction, not a result.
