---
title: "Where AgentMemory ranked first on LoCoMo: Which questions made the difference"
category: research
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/research/locomo-retrieval
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Where AgentMemory ranked first on LoCoMo: Which questions made the difference."
relates_to:
  - by-subject/agentmemory-site/research/agentmemory-site-research-locomo-retrieval.md
  - by-subject/agentmemory-site/research/agentmemory-site-research-locomo-retrieval-3.md
---

# Where AgentMemory ranked first on LoCoMo

> Source: https://www.agent-memory.dev/research/locomo-retrieval · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Where AgentMemory ranked first on LoCoMo: Which questions made the difference.

## [Which questions made the difference](https://www.agent-memory.dev/research/locomo-retrieval\#which-questions-made-the-difference)

At 1,200 tokens, AgentMemory and Mem0 both found the evidence for 971 questions. They split another 250. AgentMemory found 140 that Mem0 missed, and Mem0 found 110 that AgentMemory missed. The two systems missed the same 310 questions.[\[2\] ](https://www.agent-memory.dev/research/locomo-retrieval#ref-2)

| Type | AgentMemory | Mem0 | Net |
| --- | --- | --- | --- |
| [Single-hop](by-subject/agentmemory-site/general/agentmemory-site-vs.md) | 726 / 840 | 682 / 840 | +44 |
| [Temporal](by-subject/agentmemory-site/general/agentmemory-site-vs.md) | 256 / 320 | 262 / 320 | −6 |
| [Multi-hop](by-subject/agentmemory-site/general/agentmemory-site-vs.md) | 93 / 279 | 97 / 279 | −4 |
| [Open-domain](by-subject/agentmemory-site/general/agentmemory-site-vs.md) | 36 / 92 | 40 / 92 | −4 |

Complete evidence at 1,200 tokens

The entire lead came from single-hop questions like the recipe request, where one fact settles the question. The 44 extra hits in that group outweighed 14 fewer hits across the other three categories. Mem0 did better on questions about timing and questions that required connecting several facts.

We also checked how often just one of the five systems found all the evidence. AgentMemory did that 42 times, including John's reply. Mem0 did it 25 times, Supermemory and Hindsight eight times each, and LangGraph once. All five missed 255 questions.[\[3\] ](https://www.agent-memory.dev/research/locomo-retrieval#ref-3)

## [How a short reply moves up](https://www.agent-memory.dev/research/locomo-retrieval\#how-a-short-reply-moves-up)

How did John's reply move from 46th in our keyword ranking to eighth in hybrid search? The hybrid path compares each candidate with the question using a local MiniLM model and adds a small bonus for a strong keyword match. It also looks one turn on either side of a strong match. A reply from the other speaker can borrow some of that score. The boost stops there.

That matters when one person names the subject and the next person just says what to do. In a code review, the first message might name a failing migration. The next might say to roll it back after the export finishes. A search that returns only the first message leaves the next agent guessing about timing.

Across the full set, switching from [lexical search](by-subject/agentmemory-site/general/agentmemory-site-vs.md) to hybrid raised coverage from 1,066 to 1,111. We changed both semantic scoring and the way neighboring replies contribute. This comparison cannot tell us how much of the gain came from either change alone.

## [When the ranking changes](https://www.agent-memory.dev/research/locomo-retrieval\#when-the-ranking-changes)

We kept each system's original order for the main comparison. In a separate experiment, we combined each system's ranking with the ranking from the same BGE embedding model. [With that extra step](by-subject/agentmemory-site/general/agentmemory-site-vs.md), Mem0 led hybrid AgentMemory by 1,150 to 1,134 at 1,200 tokens. Hindsight jumped from 952 to 1,077. That reranking step ran outside all five systems.

For a new agent, start with a few handoffs you can check by hand. Mark the exact messages the next agent needs. Run the search, trim the results to your real prompt budget and read what survived. A missing decision and a decision the model ignored call for different fixes.
