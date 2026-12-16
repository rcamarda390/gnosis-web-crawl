---
title: "LLM Wiki v2"
category: research
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/research/llm-wiki-v2
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use LLM Wiki v2."
relates_to:
  - by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2-2.md
---

# LLM Wiki v2

> Source: https://www.agent-memory.dev/research/llm-wiki-v2 · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use LLM Wiki v2.

Memory for agents needs a lifecycle, not a pile of pages: what LLM Wiki v2 argues, and how agentmemory turns each part of it into running code.

Read the original:[LLM Wiki v2: What Breaks at Scale](https://rohitghumare.com/blog/llm-wiki-v2/) · [LLM Wiki v2 (gist)](https://gist.github.com/rohitg00/2067ab416f7bbe447c1977edaaa681e2)

On this page

1. [The argument](by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2.md)
2. [How agentmemory implements it](by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2.md)
   1. [Observations](by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2.md)
   2. [Compression](by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2.md)
   3. [Consolidated memories and lessons](by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2.md)
   4. [The knowledge graph](by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2.md)
   5. [Decay and reinforcement](by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2.md)
   6. [Recall](by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2.md)
3. [Where the code does less than the essay](by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2.md)
4. [Papers that build on it](by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2.md)
5. [References](by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2.md)
6. [Cite this article](by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2.md)

## LLM Wiki v2 (continued 1)

LLM Wiki v2 started as a gist in April 2026[\[1\] ](https://www.agent-memory.dev/research/llm-wiki-v2#ref-1) and became a longer essay in August[\[2\] ](https://www.agent-memory.dev/research/llm-wiki-v2#ref-2). Both are linked above and are the canonical text. This page states the argument briefly and then shows where each part of it lives in agentmemory's code, including the places where the code does less than the essay asks.

## [The argument](https://www.agent-memory.dev/research/llm-wiki-v2\#the-argument)

Andrej Karpathy's LLM Wiki idea file[\[3\] ](https://www.agent-memory.dev/research/llm-wiki-v2#ref-3) has a model keep a folder of markdown pages current from raw sources, with three operations: ingest, query and lint. It works. Run it across thousands of sessions, past a few hundred pages, with more than one agent writing, and it degrades in predictable ways: every claim is treated as equally true forever, the index gets too long to read, and the bookkeeping depends on someone remembering to do it.

LLM Wiki v2 says the missing piece is a lifecycle. Facts carry confidence. New facts supersede old ones instead of being stapled next to them. Unused facts fade. Raw observations get promoted into longer-lived knowledge only as evidence accumulates. Entities and typed relations sit next to the pages, search fuses keyword, vector and graph results, and hooks run the maintenance on their own.

> The wiki is the output. The schema is the program, and it is the part worth writing carefully.

LLM Wiki v2: What Breaks at Scale
