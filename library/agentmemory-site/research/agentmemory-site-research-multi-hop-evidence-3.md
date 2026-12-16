---
title: "What fits in 200 tokens of evidence?: Two tokens at the start of a reply"
category: research
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/research/multi-hop-evidence
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use What fits in 200 tokens of evidence?: Two tokens at the start of a reply."
relates_to:
  - by-subject/agentmemory-site/research/agentmemory-site-research-multi-hop-evidence.md
  - by-subject/agentmemory-site/research/agentmemory-site-research-multi-hop-evidence-2.md
  - by-subject/agentmemory-site/research/agentmemory-site-research-multi-hop-evidence-4.md
---

# What fits in 200 tokens of evidence?

> Source: https://www.agent-memory.dev/research/multi-hop-evidence · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use What fits in 200 tokens of evidence?: Two tokens at the start of a reply.

## [Two tokens at the start of a reply](https://www.agent-memory.dev/research/multi-hop-evidence\#two-tokens-at-the-start-of-a-reply)

On the first 150 questions, removing just the yes/no guidance cut binary replies from 148 to two for Qwen3 0.6B. Exact answers barely moved, from four to seven. The short prompt got 36 right. Keeping that prompt and starting the assistant’s reply with “Answer:” raised the count to 55.

We chose that prefix before testing 300 new questions. Both models read the same passages for all three formats at each budget. The prefix cost two extra input tokens. We scored the continuation exactly as generated, with the same normalization as before.

| Reader | Tokens | Full | Short | Prefill |
| --- | --- | --- | --- | --- |
| Qwen3 0.6B | 128 | 11 | 86 | 119 |
| Qwen3 0.6B | 200 | 9 | 80 | 121 |
| Qwen3 0.6B | 400 | 12 | 73 | 116 |
| Qwen3 1.7B | 128 | 82 | 137 | 148 |
| Qwen3 1.7B | 200 | 77 | 133 | 149 |
| Qwen3 1.7B | 400 | 80 | 139 | 144 |

Exact answers out of 300. Prefill uses the short instruction plus two input tokens.

At 200 tokens, Qwen3 1.7B gained 23 exact answers and lost seven when we added the prefix. With 128 tokens and the same prefix it got 148 right, just one fewer than at 200. Doubling the budget from 200 to 400 improved evidence coverage from 252 to 286 questions, yet the reader gave five fewer exact answers.

## [Where the comparison results split](https://www.agent-memory.dev/research/multi-hop-evidence\#where-the-comparison-results-split)

Only 97 of the 450 questions asked for a comparison. We added the next 160 comparisons to look more closely. On those additional questions, complete evidence fell from 148 to 146. GPT went from 111 to 116 correct and Claude went from 124 to 123.

Across all 257 comparisons, Claude gained nine exact answers and lost nine. GPT gained five on balance. These questions overlap the original sample, so the two sets contain 610 distinct questions in total.

This experiment used the opt-in passage evaluator. It leaves default memory search unchanged. [Explore the three budgets](by-subject/agentmemory-site/general/agentmemory-site-benchmarks.md) or see the [separate cross-tool tests](by-subject/agentmemory-site/general/agentmemory-site-vs.md) for runs with other memory providers.

## [Reproduce this](https://www.agent-memory.dev/research/multi-hop-evidence\#reproduce-this)

Start with zero-based rows 2200 through 2649 of the HotpotQA distractor validation split. Keep the shortlist identical across both revisions. The prefix test uses rows 3500 through 3799. The aggregate file includes paired gains and losses. Repeating the reader run requires model access.

- [Qwen3 0.6B model revision](https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca)
- [Qwen3 1.7B model revision](https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e)
- [Previous selector](https://github.com/rohitg00/agentmemory/blob/397cf48488b6866832258e66156ca86e3f212bd9/eval/runner/multi-hop.ts)
- [Revised selector](https://github.com/rohitg00/agentmemory/blob/d1e4ab79c6202398ec0cf005fb0241cf4d7cb432/eval/runner/multi-hop.ts)
- [Local reader example](https://github.com/rohitg00/agentmemory/blob/4088b082d94f22162b8ecd4a599767646dcde83a/eval/README.md#prepare-evidence-for-a-short-answer-reader)
- [Passage evaluator instructions](https://github.com/rohitg00/agentmemory/blob/d1e4ab79c6202398ec0cf005fb0241cf4d7cb432/eval/README.md#prepare-evidence-for-a-short-answer-reader)

## [References](https://www.agent-memory.dev/research/multi-hop-evidence\#references)

1. [HotpotQA validation data](https://huggingface.co/datasets/hotpotqa/hotpot_qa)
2. [AgentMemory evidence coverage by token budget](by-subject/agentmemory-site/general/agentmemory-site-benchmarks.md)
3. [Paired results, model IDs and revisions (JSON)](https://www.agent-memory.dev/multi-hop-evidence.json)
4. [Selector used for the earlier API run](https://github.com/rohitg00/agentmemory/blob/6954dacf99e8b48754c40a751f47171a630636db/eval/runner/multi-hop.ts)
