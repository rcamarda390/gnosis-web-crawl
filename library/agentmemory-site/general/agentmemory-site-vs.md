---
title: "Compare memory tools"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Compare memory tools."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-vs-2.md
---

# Compare memory tools

> Source: https://www.agent-memory.dev/vs · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Compare memory tools.

We tested five tools on the same 1,731 questions. See how much evidence each retrieved or [browse all 35 comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

[Features](by-subject/agentmemory-site/general/agentmemory-site-vs.md) [Download JSON](https://www.agent-memory.dev/comparison-runs.json)

## Evidence coverage

Featured run Lexical · Experimental BGE reranking for all tools

Questions with every required supporting sentence in the first 1,200 tokens.

HotpotQA, All questions, 1,200 tokens, shared reranking

AgentMemoryLexical 97.50% 195 / 200

[Mem0](by-subject/agentmemory-site/vs/agentmemory-site-vs-mem0.md) Local Qdrant 96.00% 192 / 200

[Hindsight](by-subject/agentmemory-site/vs/agentmemory-site-vs-hindsight.md) Chunks only 94.00% 188 / 200

[LangGraph](by-subject/agentmemory-site/vs/agentmemory-site-vs-langgraph.md) InMemoryStore 94.00% 188 / 200

[Supermemory](by-subject/agentmemory-site/vs/agentmemory-site-vs-supermemory.md) Standalone 91.00% 182 / 200

SQLite FTS5 baseline 96.00% 192 / 200

AgentMemory

Rerank all with BGE

Local retrieval only. No answers were generated.

## Question overlapEach square is one question.

Both189

AgentMemory only6

Mem0 only3

Neither2

AgentMemory covered 3 more questions than Mem0.On 9 of 200 questions, only one found all the evidence.

[AgentMemory vs Mem0](by-subject/agentmemory-site/vs/agentmemory-site-vs-mem0.md)

Local development build · 12 Dec 2026How we ran the comparison

## What counts as a hit

First 200 distractor validation questions. Each search covers only the supplied articles for that question, split into passages of up to 900 UTF-16 units.

We ran AgentMemory and LangGraph locally and verified the archived results from Mem0, Supermemory and Hindsight. All five used the same questions and scoring rules.

We selected a featured run for each dataset after reviewing the results. Both use all eligible questions and the same 1,200-token limit. LoCoMo uses hybrid search and each tool’s original order. HotpotQA uses lexical search for AgentMemory and reranks all tools with BGE.

We joined up to 100 results with line breaks, then kept the selected number of tokens or results. A hit requires the full text of every cited sentence after we normalize whitespace. Repeated text can match more than one source. Empty results count as misses.

The sample includes both sets of 100 questions in order. Some questions informed development. Each tool searched the same passages within a question, without a full Wikipedia index.

[Dataset ↗](https://huggingface.co/datasets/hotpotqa/hotpot_qa/viewer/distractor/validation) · [AgentMemory build b1bf403b ↗](https://github.com/rohitg00/agentmemory/commit/b1bf403b4a255fe4e617e3639e28fa17106edd61) · [Aggregate JSON](https://www.agent-memory.dev/comparison-runs.json)

## Local configurations

- AgentMemory development build, passage expansion with local MiniLM-L6-v2, quantized 8-bit.
- AgentMemory development build, passage expansion with lexical search.
- Mem0 2.2.1, local Qdrant with FastEmbed BM25, inference disabled, threshold zero.
- Supermemory standalone 0.0.9, instant ingestion and chunk search, no query rewriting or reranking, threshold zero.
- Hindsight API slim 1.3.2, PostgreSQL 17 and pgvector, high recall budget, chunks only, no fact extraction or cross-encoder.
- LangGraph InMemoryStore (langgraph-checkpoint 4.3.2), one item per turn or passage, BGE cosine search within one namespace at a time.
- SQLite FTS5 full-text baseline, Porter stemming, OR query, rank then row ID.

Other memory tools use local BGE embeddings. We used the same Qwen3 tokenizer to count tokens for every tool. The optional reranker combines each result’s original rank with its [BGE similarity rank](https://huggingface.co/Qdrant/bge-small-en-v1.5-onnx-Q/tree/aa8f8b060edb00e03bfdd08813a2949946c8ba55) using reciprocal rank fusion (k = 60). This experiment runs outside the products. LangGraph already orders these results by BGE similarity.

PrecisionMemBench External test by Tenure · 11 tools · September 2026
