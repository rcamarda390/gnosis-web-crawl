---
title: "LLM Wiki v2: Papers that build on it"
category: research
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/research/llm-wiki-v2
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use LLM Wiki v2: Papers that build on it."
relates_to:
  - by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2.md
  - by-subject/agentmemory-site/research/agentmemory-site-research-llm-wiki-v2-3.md
---

# LLM Wiki v2

> Source: https://www.agent-memory.dev/research/llm-wiki-v2 · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use LLM Wiki v2: Papers that build on it.

## [Papers that build on it](https://www.agent-memory.dev/research/llm-wiki-v2\#papers-that-build-on-it)

Researchers writing about memory for AI agents cite LLM Wiki v2 as prior art. Each entry links to the paper. The same list, together with papers that cite agentmemory itself, is on [How it works](by-subject/agentmemory-site/general/agentmemory-site-how-it-works.md).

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

## [References](https://www.agent-memory.dev/research/llm-wiki-v2\#references)

01. [Rohit Ghumare, LLM Wiki v2 (gist), April 2026](https://gist.github.com/rohitg00/2067ab416f7bbe447c1977edaaa681e2)
02. [Rohit Ghumare, LLM Wiki v2: What Breaks at Scale, August 2026](https://rohitghumare.com/blog/llm-wiki-v2/)
03. [Andrej Karpathy, LLM Wiki idea file](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
04. [agentmemory hooks, src/hooks/](https://github.com/rohitg00/agentmemory/tree/main/src/hooks)
05. [isAutoCompressEnabled, src/config.ts](https://github.com/rohitg00/agentmemory/blob/main/src/config.ts)
06. [Consolidation pipeline and applyDecay, src/functions/consolidation-pipeline.ts](https://github.com/rohitg00/agentmemory/blob/main/src/functions/consolidation-pipeline.ts)
07. [reinforceLesson and decayLesson, src/functions/lessons.ts](https://github.com/rohitg00/agentmemory/blob/main/src/functions/lessons.ts)
08. [mem::auto-forget, src/functions/auto-forget.ts](https://github.com/rohitg00/agentmemory/blob/main/src/functions/auto-forget.ts)
09. [Reciprocal rank fusion, src/state/hybrid-search.ts](https://github.com/rohitg00/agentmemory/blob/main/src/state/hybrid-search.ts)
10. [Budgeted recall, docs/recall.md](https://github.com/rohitg00/agentmemory/blob/main/docs/recall.md)
11. [Heuristic and LLM graph extraction, src/functions/graph.ts](https://github.com/rohitg00/agentmemory/blob/main/src/functions/graph.ts)

## [Cite this article](https://www.agent-memory.dev/research/llm-wiki-v2\#cite-this-article)

```
@article{llm-wiki-v2,
  title = {LLM Wiki v2},
  author = {Ghumare, Rohit},
  year = {2026},
  url = {https://rohitghumare.com/blog/llm-wiki-v2/},
  date = {2026-04-06}
}
```

ps: agentmemory is open source and runs on your machine. [Install it](by-subject/agentmemory-site/general/agentmemory-site-index.md) to give your coding agent the lifecycle described here.
