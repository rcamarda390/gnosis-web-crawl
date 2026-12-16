---
title: "Where AgentMemory ranked first on LoCoMo: What we measured"
category: research
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/research/locomo-retrieval
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Where AgentMemory ranked first on LoCoMo: What we measured."
relates_to:
  - by-subject/agentmemory-site/research/agentmemory-site-research-locomo-retrieval.md
  - by-subject/agentmemory-site/research/agentmemory-site-research-locomo-retrieval-2.md
---

# Where AgentMemory ranked first on LoCoMo

> Source: https://www.agent-memory.dev/research/locomo-retrieval · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Where AgentMemory ranked first on LoCoMo: What we measured.

## [What we measured](https://www.agent-memory.dev/research/locomo-retrieval\#what-we-measured)

We used 5,882 turns from ten conversations in the LoCoMo dataset.[\[4\] ](https://www.agent-memory.dev/research/locomo-retrieval#ref-4) We excluded adversarial questions, four questions without evidence and five with turn IDs we could not resolve. We joined up to 100 results with line breaks, counted tokens with the Qwen3 tokenizer and normalized whitespace before matching. Identical text could satisfy multiple citations. No model generated or graded answers.[\[1\] ](https://www.agent-memory.dev/research/locomo-retrieval#ref-1)[\[2\] ](https://www.agent-memory.dev/research/locomo-retrieval#ref-2)

We ran AgentMemory development build b1bf403b and LangGraph InMemoryStore locally. We verified archived results for Mem0 with local Qdrant and inference off, Supermemory standalone with chunk search, and Hindsight with chunks only. The [run record](https://www.agent-memory.dev/comparison-runs.json) lists versions and disabled features. Hosted services may behave differently.

We used these conversations during development and chose the featured settings after seeing the results. Questions within a conversation share context. We need fresh conversations to find out whether the 30-question lead holds up.

## [Reproduce this](https://www.agent-memory.dev/research/locomo-retrieval\#reproduce-this)

Download the overlap file and run this command in the same directory with Node.js. It reconstructs the chart from aggregate counts. Each line gives the system name, then the number of hits at 1,200 tokens, 400 tokens and five results. This checks the arithmetic without rerunning the providers.

```
node <<'JS'
const run = require('./locomo-overlap-2026-12-12.json')
for (const name of run.systems) {
  const rows = run.patterns.filter(r => r.covered.includes(name))
  const sum = key => rows.reduce((n, r) => n + r[key], 0)
  console.log(name, sum('long'), sum('short'), sum('five'))
}
JS
```

- [Download the five-system overlap counts (JSON)](https://www.agent-memory.dev/locomo-overlap-2026-12-12.json)
- [Explore the local comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

## [References](https://www.agent-memory.dev/research/locomo-retrieval\#references)

1. [LoCoMo dataset, conversation conv-43, session 15, turns D15:33 and D15:34](https://github.com/snap-research/locomo/blob/cbfbc1dba6bc53d00625212a0f22d55ffee7c1fc/data/locomo10.json)
2. [Local retrieval scores, tokenizer, versions and scoring rules](https://www.agent-memory.dev/comparison-runs.json)
3. [Five-system overlap counts for all three cutoffs, December 12, 2026](https://www.agent-memory.dev/locomo-overlap-2026-12-12.json)
4. [Maharana et al., Evaluating Very Long-Term Conversational Memory of LLM Agents](https://snap-research.github.io/locomo/)

## [Cite this article](https://www.agent-memory.dev/research/locomo-retrieval\#cite-this-article)

```
@article{locomo-retrieval,
  title = {Where AgentMemory ranked first on LoCoMo},
  author = {Ghumare, Rohit},
  year = {2026},
  url = {https://www.agent-memory.dev/research/locomo-retrieval},
  date = {2026-12-12}
}
```
