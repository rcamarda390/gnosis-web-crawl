---
title: "How we measure search quality: So how good is \"good\"? Industry context"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/how-we-measure-search.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use How we measure search quality: So how good is \"good\"? Industry context."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-how-we-measure-search.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-how-we-measure-search-3.md
---

# How we measure search quality

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/how-we-measure-search.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use How we measure search quality: So how good is "good"? Industry context.

## So how good is "good"? Industry context

The standard yardstick is BEIR — 18 datasets covering science,
finance, arguments, medical literature, biographies, forums. Run the
same queries on each, average the nDCG@10. That single number tells you
how *generally* capable a retriever is.

Here's where the major players land in April 2026:

| System | BEIR average nDCG@10 | Notes |
|---|---:|---|
| BM25 (the keyword baseline) | 0.43 | Free, fast, the floor for 30 years |
| gnosis-mcp default embedder (mdbr-leaf-ir, 23 M params) | ~0.54 | #1 in the ≤100 M class on the public leaderboard |
| BGE-Large-EN (335 M) | 0.52 | 14× heavier, lower score |
| OpenAI text-embedding-3-large | 0.55 | Cloud only, paid per query |
| Cohere Embed v4 | 0.54 | Cloud only, paid per query |
| Voyage-Large-2 (top of leaderboard) | 0.55 | Cloud only, paid per query |

We ship the best free, local, small-model embedder available in 2026.
Nothing in the same size class beats it. You match commercial cloud
models on quality without sending your docs to a cloud API.

## What this looks like on a real dataset

SciFact — a public benchmark for retrieving scientific evidence
(5 183 papers, 300 questions). Every retrieval system on Earth has
been measured on this thing.

| System | nDCG@10 |
|---|---:|
| Random | ~0.10 |
| BM25 (canonical Lucene baseline) | 0.679 |
| gnosis-mcp (keyword only) | 0.671 |
| ColBERTv2 (much heavier model) | 0.693 |
| Dense + cross-encoder rerank | 0.745 |
| Specialised biomedical models | 0.78+ |

Our keyword path is within 1% of the canonical BM25 baseline —
the 30-year-old gold standard for general-purpose retrieval. To beat it
on a domain like biomedical literature, you'd need a model fine-tuned
specifically on biomedical text. That's an explicit choice we don't
make: gnosis-mcp is meant to be useful for *your* docs, whatever they
are, with zero configuration.

## On your own corpus, the numbers go up

The real question isn't "what does gnosis-mcp score on someone else's
dataset?" — it's "how does it do on *yours*?"

We dogfooded on our own /knowledge corpus: 558 markdown files
(architecture docs, integration guides, runbooks), 25 hand-written
real-developer questions ("how do I deploy safely?", "how does the
affiliate system work?", "where's the meta API reference?").

v0.11 numbers (after the chunk-size tune):

| Metric | Score | Where this lands | Δ vs v0.10 |
|---|---:|---|---:|
| Hit@5 | 0.92 | The right doc is in the top 5 for 23 / 25 questions | — |
| nDCG@10 | 0.87 | Top of the "very good" tier | +0.03 |
| MRR | 0.81 | The right doc is usually result #1 or #2 | +0.03 |
| p95 | 7 ms | Imperceptible | — |

The +3-point lift came from changing one env var: GNOSIS_MCP_CHUNK_SIZE
from 4000 to 2000 chars. See [bench-experiments-2026-04-18](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-bench-experiments-2026-04-18.md)
for the full chunk-size sweep and why 2000 is the peak.

When the corpus matches the queries — same words, same domain — BM25
keyword search dominates. Embeddings help when queries are paraphrased
("how do I cancel a customer's subscription" against docs that say
"unsubscribe a user") or when there's a lot of synonymy (medical, legal).
