---
title: "agentmemory vsSupermemory"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/supermemory
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsSupermemory."
relates_to:
  - by-subject/agentmemory-site/vs/agentmemory-site-vs-supermemory-2.md
---

# agentmemory vsSupermemory

> Source: https://www.agent-memory.dev/vs/supermemory · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsSupermemory.

Your agent needs the reason for an API change. Did the decision happen in a coding session or in a design document on a shared drive?

## AgentMemory led Supermemory Local at all three cutoffs

[Download results](https://www.agent-memory.dev/retrieval-0.9.37.json)

Each dataset has three scores per tool, one for the first five results and one each for the first 400 and 1,200 tokens. A question counts only if the tool retrieved every supporting sentence or turn. We compared the AgentMemory 0.9.37 candidate with archived local runs.

| Tool | Top 5 | 400 tokens | 1,200 tokens |
| --- | --- | --- | --- |
| AgentMemory | 94% (188 of 200) | 87.5% (175 of 200) | 96.5% (193 of 200) |
| Supermemory Local | 76% (152 of 200) | 66.5% (133 of 200) | 91% (182 of 200) |

HotpotQA200 questions

| Tool | Top 5 | 400 tokens | 1,200 tokens |
| --- | --- | --- | --- |
| AgentMemory | 56.11% (859 of 1531) | 63.88% (978 of 1531) | 74% (1133 of 1531) |
| Supermemory Local | 44.42% (680 of 1531) | 55.52% (850 of 1531) | 67.6% (1035 of 1531) |

LoCoMo1,531 questions

## Earlier runs · 12 Dec 2026

[Features](by-subject/agentmemory-site/vs/agentmemory-site-vs-supermemory.md) [Download JSON](https://www.agent-memory.dev/comparison-runs.json)

## Evidence coverage

Featured run Hybrid · Original rankings

Questions with every required conversation turn in the first 1,200 tokens.

LoCoMo, All questions, 1,200 tokens, original order

AgentMemoryHybrid, MiniLM 72.57% 1,111 / 1,531

SupermemoryStandalone 67.60% 1,035 / 1,531

AgentMemory

Rerank all with BGE

Local retrieval only. No answers were generated.

## Question overlapEach square is one question.

Both928

AgentMemory only183

Supermemory only107

Neither313

AgentMemory covered 76 more questions than Supermemory.On 290 of 1,531 questions, only one found all the evidence.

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
- Supermemory standalone 0.0.9, instant ingestion and chunk search, no query rewriting or reranking, threshold zero.

Other memory tools use local BGE embeddings. We used the same Qwen3 tokenizer to count tokens for every tool. The optional reranker combines each result’s original rank with its [BGE similarity rank](https://huggingface.co/Qdrant/bge-small-en-v1.5-onnx-Q/tree/aa8f8b060edb00e03bfdd08813a2949946c8ba55) using reciprocal rank fusion (k = 60). This experiment runs outside the products. LangGraph already orders these results by BGE similarity.

PrecisionMemBench External test by Tenure · 2 tools · September 2026
