---
title: "Beat grep first: Retrieval is no longer the bottleneck"
category: research
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/research/beat-grep-first
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Beat grep first: Retrieval is no longer the bottleneck."
relates_to:
  - by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first.md
  - by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first-2.md
  - by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first-4.md
---

# Beat grep first

> Source: https://www.agent-memory.dev/research/beat-grep-first · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Beat grep first: Retrieval is no longer the bottleneck.

## [Retrieval is no longer the bottleneck](https://www.agent-memory.dev/research/beat-grep-first\#retrieval-is-no-longer-the-bottleneck)

Retrieval scores say the evidence was found. They do not say the agent used it. So we ran LongMemEval-S end to end: agentmemory retrieves the top 10 sessions, a reader model answers, and the benchmark's own judge grades the answer. With gpt-4o-mini-2024-07-18 as the reader and gpt-4o-2024-08-06 as the judge, a full 500-question run scored 64.2%, while retrieval had put at least one gold session in front of the reader for 98.7% of the questions that have gold evidence sessions (the hit rate leaves out questions without them, while the 64.2% counts all 500)[\[5\] ](https://www.agent-memory.dev/research/beat-grep-first#ref-5).

The receipts show where the answers went wrong. The reader got 4 of 30 preference questions right and about 47% of multi-session questions, which are the two types where retrieval beats grep by the widest margin. It ignored preferences stated in passing and miscounted across sessions while reading long raw transcripts.

LongMemEval ships official reader modes for this. Rendering the history as JSON and asking for a reading note per session first (chain-of-note), plus step-by-step answering, took the same questions from 4 to 18 of 30 on preference and from 13 to 22 of the first 40 multi-session questions, with the same retrieval, reader model and judge[\[5\] ](https://www.agent-memory.dev/research/beat-grep-first#ref-5).

Same retrieval, different reading

- Preference, default reader4/30
- Preference, chain-of-note18/30
- Multi-session (first 40), default13/40
- Multi-session (first 40), chain-of-note22/40

LongMemEval-S, reader gpt-4o-mini-2024-07-18, judge gpt-4o-2024-08-06, agentmemory k = 10. Before: the full run's receipts for the same question IDs. After: the official step-by-step, JSON history and chain-of-note modes. Development runs from PR #1909, not leaderboard scores.

## [Retrieval is no longer the bottleneck](https://www.agent-memory.dev/research/beat-grep-first\#retrieval-is-no-longer-the-bottleneck) (cont. 1)

That changes what a memory layer has to do. Handing back the right sessions is necessary and, on these questions, mostly solved. The work now is in what memory hands back: compact records instead of raw transcripts, dates attached, the stated preference surfaced as a preference, and a budget so the reader is not drowning. That is why agentmemory's recall returns ranked records under a token budget with ids to expand, and why consolidation turns sessions into facts, procedures and lessons instead of storing more transcript.

## [What this means for agentmemory](https://www.agent-memory.dev/research/beat-grep-first\#what-this-means-for-agentmemory)

- BM25 stays the default and stays keyless. It beat grep by 12.6 points on LongMemEval strict recall with no API key.
- Vectors stay optional. They helped on paraphrased queries in the v0.6.0 experiment, and they cost an embedding provider.
- Grep stays in every evaluation as the baseline, including the runs where it wins.
- The next gains are on the reading side: what recall returns and in what shape, measured end to end with the benchmark's own judge.
