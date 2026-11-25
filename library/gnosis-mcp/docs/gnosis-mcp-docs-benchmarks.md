---
title: "Benchmarks"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/benchmarks.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Benchmarks."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-benchmarks-2.md
---

# Benchmarks

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/benchmarks.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Benchmarks.

Captured on gnosis-mcp v0.11.0, Python 3.14, Linux x86_64 laptop CPU.

Four distinct benchmark suites — each answers a different question.

## TL;DR

| Question | Answer |
|----------|--------|
| How fast is search? | 9 463 QPS, 0.16 ms p95 on 100 docs; 839 QPS, 3.0 ms p95 on 5 000 docs (SQLite keyword) |
| How does it score on a public benchmark? | nDCG@10 = 0.671, Hit@5 = 0.73 on BEIR SciFact — within 1 % of the BM25 reference baseline (0.679) |
| How does it compare vs other tools? | Beats txtai on nDCG@10 by +14 %, on Hit@5 by +9 %; ingest 6× faster |
| Is retrieval accurate on our own corpus? | Hit Rate@5 = 1.00, MRR = 0.95, P@5 = 0.67 on 10 eval cases |
| Does hybrid search help? | Dataset-dependent. On SciFact (scientific) no lift over keyword. On real-world docs the local ONNX model contributes meaningfully |
| What does an agent pay per tool call? | ~8.7 ms mean, 13.0 ms p95 end-to-end through the MCP stdio protocol |
| How fast is ingest? | ~18–21 K chunks/s keyword-only (see §5). With local ONNX embeddings enabled, throughput is dominated by the embedder — budget ~30 docs/s on laptop CPU, varies with doc length |
| What improved in v0.11? | +3 points nDCG@10 on our real dev-docs corpus (0.8407 → 0.8702) — one config change: GNOSIS_MCP_CHUNK_SIZE lowered 4000 → 2000. Full sweep in [bench-experiments](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-bench-experiments-2026-04-18.md) |

## 1. BEIR / SciFact — public retrieval benchmark

SciFact is the standard scientific-claim retrieval benchmark (5 183 docs,
300 test queries). Numbers here are directly comparable to published IR
baselines.

| Tool | nDCG@10 | MRR@10 | Hit@5 | Recall@10 | p50 | p95 | Ingest |
|------|--------:|-------:|------:|----------:|----:|----:|-------:|
| gnosis-mcp (keyword) | 0.6712 | 0.6401 | 0.7300 | 0.7938 | 13.4 ms | 27.1 ms | 24.0 s |
| gnosis-mcp (hybrid) | 0.6712 | 0.6401 | 0.7300 | 0.7938 | 17.5 ms | 32.5 ms | 181.4 s |
| txtai (all-MiniLM-L6-v2) | 0.5869 | 0.5527 | 0.6700 | 0.7001 | 3.7 ms | 5.1 ms | 141.8 s |
| *Reference: BM25 baseline* | *0.679* | *—* | *—* | *—* | *—* | *—* | *—* |
| *Reference: ColBERTv2*  | *0.693* | *—* | *—* | *—* | *—* | *—* | *—* |

Reading:
- gnosis-mcp's FTS5 keyword path is within 1 % of the Lucene BM25 baseline
  — the gold standard that hybrid / dense retrievers have historically
  struggled to beat on SciFact.
- txtai's dense-only result (0.59) illustrates the classic dense-retrieval
  tax on scientific-domain corpora with a general-purpose embedder.
- Hybrid mode adds vector lookup latency (~4 ms) but doesn't lift ranking
  quality on this dataset. That's *expected*: SciFact's vocabulary is
  specialised enough that a generic 384-dim model can't add signal beyond
  BM25. Expect larger deltas on conversational / ambiguous corpora —
  e.g. FIQA (finance QA), or your own project docs.

Reproduce:
```bash
pip install 'gnosis-mcp[embeddings] @ .' beir txtai
uv run python tests/bench/bench_compare.py --dataset scifact \
  --tools gnosis-keyword,gnosis-hybrid,txtai
```

Other BEIR datasets worth trying: nfcorpus (medical), fiqa (finance QA),
arguana (argument retrieval). Run any of them with
tests/bench/bench_beir.py --dataset <name>.

## 2. Search speed — SQLite FTS5 (scale curve)

Synthetic corpus, 1 000 queries each, median of 3 runs, in-memory DB.

| Docs | Chunks | Ingest (s) | QPS | p50 (ms) | p95 (ms) | p99 (ms) | Hit rate |
|-----:|-------:|-----------:|-----:|---------:|---------:|---------:|---------:|
| 100 | 300 | 0.015 | 9 463 | 0.10 | 0.16 | 0.19 | 1.00 |
| 500 | 1 500 | 0.088 | 3 945 | 0.22 | 0.44 | 0.48 | 1.00 |
| 1 000 | 3 000 | 0.179 | 2 768 | 0.29 | 0.72 | 0.78 | 1.00 |
| 2 000 | 6 000 | 0.319 | 1 889 | 0.38 | 1.23 | 1.32 | 1.00 |
| 5 000 | 15 000 | 0.844 | 839 | 0.80 | 2.97 | 3.54 | 1.00 |
| 10 000 | 30 000 | 1.642 | 471 | 1.38 | 5.60 | 6.29 | 1.00 |

Sub-millisecond p95 through 2 000 docs. Still sub-10 ms at 10 000 docs — well under the 1-second budget an LLM agent can tolerate per tool call.

Reproduce:
```bash
uv run python tests/bench/bench_search.py --docs 1000 --queries 1000 --json
```
