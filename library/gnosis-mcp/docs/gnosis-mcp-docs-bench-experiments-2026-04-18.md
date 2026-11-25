---
title: "Bench experiments — what actually moves retrieval quality"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/bench-experiments-2026-04-18.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Bench experiments — what actually moves retrieval quality."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-bench-experiments-2026-04-18-2.md
---

# Bench experiments — what actually moves retrieval quality

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/bench-experiments-2026-04-18.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Bench experiments — what actually moves retrieval quality.

A clean, reproducible sweep across BEIR SciFact and a real-world developer
docs corpus (/knowledge, 558 markdown files, 25 hand-written golden
queries). Goal: find out which "obvious" retrieval improvements actually
work, and which are traps.

> All numbers from a single laptop run on April 2026, gnosis-mcp
> v0.11.0, Python 3.14, SQLite + sqlite-vec, MongoDB/mdbr-leaf-ir
> (384-dim, 23M params) for the embedder unless otherwise noted,
> cross-encoder/ms-marco-MiniLM-L6-v2 for the reranker. Reproduce with
> tests/bench/bench_sweep.py, tests/bench/bench_real_corpus.py, and
> scripts/bench-embedders.sh.

## TL;DR — four counter-intuitive findings

1. The MS-MARCO reranker actively hurts retrieval on developer docs
   (-27 nDCG@10 on our /knowledge corpus). It's optimised for MS-MARCO
   web Q&A and applies a stylistic prior that misranks documentation
   passages. Default for dev-doc users: leave it off.

2. Hybrid search ≡ keyword search on vocabulary-matched corpora. When
   queries and docs share terminology (BM25's home turf), the dense arm
   adds latency without changing the top-k. Both SciFact and our
   /knowledge corpus exhibit this — same nDCG/MRR/Hit@5 down to four
   decimal places. RRF is doing exactly what it should; there's just no
   signal for it to fuse.

3. Title prepending is dataset-dependent. A documented +2-5 nDCG point
   trick from the chunking literature; on our corpus it gives keyword
   +0.5 points but costs hybrid -9.6 points because the embedder
   over-weights repeated boilerplate.

4. Bigger embedders don't win on dev docs. Three models spanning 23M →
   335M params (a 15× range), three different architectures — all tied at
   0.8702 nDCG@10 / 0.7933 MRR / 0.92 Hit@5 to four decimal places on
   our /knowledge corpus. The 23M-param default is 13-32× faster to
   ingest for identical retrieval quality. Default stays mdbr-leaf-ir.
   See Experiment 6 below.

## Experiment 1 — reranker impact on BEIR SciFact

| Mode | nDCG@10 | Hit@5 | Recall@10 | p95 |
|---|---:|---:|---:|---:|
| keyword (BM25/FTS5) | 0.6700 | 0.7333 | 0.7947 | 26 ms |
| keyword + rerank (top-50 → top-10) | 0.6701 | 0.7633 | 0.7884 | 2 920 ms |
| hybrid (RRF, k=60) | 0.6700 | 0.7333 | 0.7947 | 36 ms |

Reading.
- Reranker barely moves nDCG (it shuffles within rank — same docs end up
  in top-10).
- Reranker does lift Hit@5 by ~3 points: it pulls relevant docs from
  ranks 6-50 into the top-5.
- The latency cost is 110×. With a top-20 pool instead of top-50 the cost
  drops to ~40× — still significant.

Verdict for BEIR-class scientific corpora: worth it if downstream
consumes top-3 to top-5. Skip if you sample top-10+ anyway.

## Experiment 2 — real corpus (/knowledge, 558 dev docs, 25 golden queries)

| Mode | nDCG@10 | MRR@10 | Hit@5 | Hit@10 | p95 |
|---|---:|---:|---:|---:|---:|
| keyword | 0.8407 | 0.7813 | 0.9200 | 0.9200 | 7 ms |
| hybrid (RRF k=60) | 0.8407 | 0.7813 | 0.9200 | 0.9200 | 11 ms |
| hybrid + rerank (MS-MARCO MiniLM L6) | 0.5674 | 0.4370 | 0.6800 | 0.8000 | 2 937 ms |

The reranker drops nDCG from 0.84 → 0.57 — destroying retrieval
quality. Why?

The MS-MARCO model was trained on web Q&A snippets ("the cat is on the
mat" relevance to "where is the cat?"). It has a strong stylistic prior
for *answer-shaped* passages. Our corpus is *documentation-shaped*:
guides, configs, reference. The reranker scores docs that look more like
web answers — which are often less relevant — higher than the actual
matches BM25 surfaced.

Practical implication: the existing
GNOSIS_MCP_RERANK_ENABLED=true flag is documented as "opt-in for
quality"; it should additionally come with a domain warning, and the
default reranker model should probably be a domain-agnostic reranker
(BGE family) rather than MS-MARCO MiniLM.
