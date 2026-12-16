---
title: "Where AgentMemory ranked first on LoCoMo"
category: research
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/research/locomo-retrieval
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Where AgentMemory ranked first on LoCoMo."
relates_to:
  - by-subject/agentmemory-site/research/agentmemory-site-research-locomo-retrieval-2.md
---

# Where AgentMemory ranked first on LoCoMo

> Source: https://www.agent-memory.dev/research/locomo-retrieval · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Where AgentMemory ranked first on LoCoMo.

In our local test at 1,200 tokens, AgentMemory led Mem0 by 30 questions and Supermemory by 76.

On this page

1. [What fits in the prompt](by-subject/agentmemory-site/research/agentmemory-site-research-locomo-retrieval.md)
2. [Which questions made the difference](by-subject/agentmemory-site/research/agentmemory-site-research-locomo-retrieval.md)
3. [How a short reply moves up](by-subject/agentmemory-site/research/agentmemory-site-research-locomo-retrieval.md)
4. [When the ranking changes](by-subject/agentmemory-site/research/agentmemory-site-research-locomo-retrieval.md)
5. [What we measured](by-subject/agentmemory-site/research/agentmemory-site-research-locomo-retrieval.md)
6. [Reproduce this](by-subject/agentmemory-site/research/agentmemory-site-research-locomo-retrieval.md)
7. [References](by-subject/agentmemory-site/research/agentmemory-site-research-locomo-retrieval.md)
8. [Cite this article](by-subject/agentmemory-site/research/agentmemory-site-research-locomo-retrieval.md)

Tim wanted John's recipe for honey garlic chicken. John offered to write it down and mail it. The reply never mentions chicken, garlic or even the word recipe. When LoCoMo asks how John planned to share it, that short reply is the evidence an agent needs.[\[1\] ](https://www.agent-memory.dev/research/locomo-retrieval#ref-1)

AgentMemory's hybrid search put Tim's request first and John's reply eighth. The first five results identify the dish but leave out how John planned to send the recipe. Even a 400-token budget had room for all eight.

## [What fits in the prompt](https://www.agent-memory.dev/research/locomo-retrieval\#what-fits-in-the-prompt)

We tested five local retrieval setups on the same 1,531 questions. For each question, we counted a hit only if the returned text contained every turn the dataset cites, in full. At 1,200 tokens, AgentMemory covered 1,111 questions (72.57%). That was 30 more than Mem0, 56 more than LangGraph, 76 more than Supermemory and 159 more than Hindsight.[\[2\] ](https://www.agent-memory.dev/research/locomo-retrieval#ref-2)

1,200 tokens

Complete evidence out of 1,531 questions

- AgentMemory1,111 · 72.57%
- Mem01,081 · 70.61%
- LangGraph1,055 · 68.91%
- Supermemory1,035 · 67.60%
- Hindsight952 · 62.18%

AgentMemory led Mem0 by 1.96 percentage points. [Compare the same questions](by-subject/agentmemory-site/general/agentmemory-site-vs.md).400 tokens

Complete evidence out of 1,531 questions

- AgentMemory917 · 59.90%
- Mem0914 · 59.70%
- Supermemory850 · 55.52%
- LangGraph833 · 54.41%
- Hindsight555 · 36.25%

The lead narrowed to three questions. [Inspect the 400-token results](by-subject/agentmemory-site/general/agentmemory-site-vs.md).5 results

Complete evidence out of 1,531 questions

- Mem0822 · 53.69%
- AgentMemory770 · 50.29%
- Supermemory680 · 44.42%
- LangGraph671 · 43.83%
- Hindsight350 · 22.86%

Mem0 covered 52 more questions than AgentMemory. [Inspect the first five results](by-subject/agentmemory-site/general/agentmemory-site-vs.md).

When we kept just the first five results, Mem0 led 822 to 770. Counting the first 1,200 tokens instead added 341 hits for AgentMemory and 259 for Mem0. A result can be a sentence or a paragraph. If your agent always takes five records, use the five-result view. If it reserves space in the prompt for memory, measure how much evidence fits in that space.
