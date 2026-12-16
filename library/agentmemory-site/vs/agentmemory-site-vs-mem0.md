---
title: "agentmemory vsMem0"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/mem0
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsMem0."
relates_to:
  - by-subject/agentmemory-site/vs/agentmemory-site-vs-mem0-2.md
---

# agentmemory vsMem0

> Source: https://www.agent-memory.dev/vs/mem0 · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsMem0.

A customer changes their preferred language. Should the next support chat remember it, or should the next coding session explain how you implemented it?

## AgentMemory led Mem0 at all three cutoffs

[Download results](https://www.agent-memory.dev/retrieval-0.9.37.json)

Each dataset has three scores per tool, one for the first five results and one each for the first 400 and 1,200 tokens. A question counts only if the tool retrieved every supporting sentence or turn. We compared the AgentMemory 0.9.37 candidate with archived local runs.

| Tool | Top 5 | 400 tokens | 1,200 tokens |
| --- | --- | --- | --- |
| AgentMemory | 94% (188 of 200) | 87.5% (175 of 200) | 96.5% (193 of 200) |
| Mem0 | 85% (170 of 200) | 72.5% (145 of 200) | 96% (192 of 200) |

HotpotQA200 questions

| Tool | Top 5 | 400 tokens | 1,200 tokens |
| --- | --- | --- | --- |
| AgentMemory | 56.11% (859 of 1531) | 63.88% (978 of 1531) | 74% (1133 of 1531) |
| Mem0 | 53.69% (822 of 1531) | 59.7% (914 of 1531) | 70.61% (1081 of 1531) |

LoCoMo1,531 questions

## Earlier runs · 12 Dec 2026

[Features](by-subject/agentmemory-site/vs/agentmemory-site-vs-mem0.md) [Download JSON](https://www.agent-memory.dev/comparison-runs.json)

## Evidence coverage

Featured run Hybrid · Original rankings

Questions with every required conversation turn in the first 1,200 tokens.

LoCoMo, All questions, 1,200 tokens, original order

AgentMemoryHybrid, MiniLM 72.57% 1,111 / 1,531

Mem0Local Qdrant 70.61% 1,081 / 1,531

AgentMemory

Rerank all with BGE

Local retrieval only. No answers were generated.

## Question overlapEach square is one question.

Both971

AgentMemory only140

Mem0 only110

Neither310

AgentMemory covered 30 more questions than Mem0.On 250 of 1,531 questions, only one found all the evidence.

Local development build · 12 Dec 2026How we ran the comparison

## What counts as a hit

10 conversations, 5,882 turns. Of 1,540 non-adversarial questions, four had no evidence and five had unresolved turn IDs.

We ran AgentMemory and LangGraph locally and verified the archived results from Mem0, Supermemory and Hindsight. All five used the same questions and scoring rules.

We selected a featured run for each dataset after reviewing the results. Both use all eligible questions and the same 1,200-token limit. LoCoMo uses hybrid search and each tool’s original order. HotpotQA uses lexical search for AgentMemory and reranks all tools with BGE.

We joined up to 100 results with line breaks, then kept the selected number of tokens or results. A hit requires the full text of every cited turn after we normalize whitespace. Repeated text can match more than one source. Empty results count as misses.

Our [session benchmark](by-subject/agentmemory-site/general/agentmemory-site-benchmarks.md) accepts three more questions with valid sessions but missing turns. Development used these conversations, so small leads may not hold on new data.

[Dataset ↗](https://github.com/snap-research/locomo/blob/cbfbc1dba6bc53d00625212a0f22d55ffee7c1fc/data/locomo10.json) · [AgentMemory build b1bf403b ↗](https://github.com/rohitg00/agentmemory/commit/b1bf403b4a255fe4e617e3639e28fa17106edd61) · [Aggregate JSON](https://www.agent-memory.dev/comparison-runs.json)

## Local configurations

- AgentMemory development build, passage expansion with local MiniLM-L6-v2, quantized 8-bit.
- AgentMemory development build, passage expansion with lexical search.
- Mem0 2.2.1, local Qdrant with FastEmbed BM25, inference disabled, threshold zero.

Other memory tools use local BGE embeddings. We used the same Qwen3 tokenizer to count tokens for every tool. The optional reranker combines each result’s original rank with its [BGE similarity rank](https://huggingface.co/Qdrant/bge-small-en-v1.5-onnx-Q/tree/aa8f8b060edb00e03bfdd08813a2949946c8ba55) using reciprocal rank fusion (k = 60). This experiment runs outside the products. LangGraph already orders these results by BGE similarity.

PrecisionMemBench External test by Tenure · 2 tools · September 2026
