---
title: "Benchmarks: 3. Retrieval quality — RAG-native metrics"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/benchmarks.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Benchmarks: 3. Retrieval quality — RAG-native metrics."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-benchmarks.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-benchmarks-3.md
---

# Benchmarks

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/benchmarks.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Benchmarks: 3. Retrieval quality — RAG-native metrics.

## 3. Retrieval quality — RAG-native metrics

Ten hand-authored query→expected-path cases (internal guides + git-history docs).

| Mode | Hit Rate@5 | MRR | Mean Precision@5 | p50 ms | p95 ms |
|------|-----------:|----:|----------------:|-------:|-------:|
| Keyword (FTS5 + BM25) | 1.000 | 0.950 | 0.668 | 0.12 | 0.27 |
| Hybrid (FTS5 + ONNX embeddings, RRF) | 1.000 | 0.950 | 0.668 | 0.24 | 0.41 |

Takeaways
- On a small corpus with distinctive keywords, keyword search already saturates — hybrid adds no lift but ~2× latency (embedding cost).
- The real payoff for hybrid appears on larger corpora with less distinctive query vocabulary (paraphrase, synonym) — not present in this test set.
- MRR = 0.95 means the first relevant document is almost always #1 in the result list.
- Precision@5 = 0.67 reflects the fact that several relevant docs exist for a given query — we return multiple correct matches in the top 5.

Reproduce:
```bash
uv run python tests/bench/bench_rag.py              # formatted table
uv run python tests/bench/bench_rag.py --json       # machine-readable
```

## 4. End-to-end MCP protocol latency

What a real MCP client (Claude Code, Cursor, Windsurf) pays per tool call —
subprocess stdio transport, full JSON-RPC round trip.

| Operation | Mean | p50 | p95 | p99 |
|-----------|-----:|----:|----:|----:|
| initialize (one-time handshake) | 407 ms | — | — | — |
| list_tools | — | 2.2 ms | — | — |
| search_docs (100 iterations) | 8.7 ms | 8.1 ms | 13.0 ms | 15.8 ms |

Compare to the in-process search bench (0.16 ms p95) — the MCP protocol overhead
is ~8 ms: JSON-RPC marshalling, stdio pipe, FastMCP dispatch, serialisation of
results. This is what dominates real-world agent latency, not the search itself.
The v0.10.13 jump from ~13 ms to ~8.7 ms came from upgrading the mcp SDK to
1.27 and the transport improvements that shipped with it.

Reproduce:
```bash
uv run python tests/bench/bench_mcp_e2e.py --queries 100
```

## 5. Ingest throughput

| Corpus | Chunks | Time (s) | Throughput |
|--------|-------:|---------:|----------:|
| 100 docs | 300 | 0.014 | ~21 000 chunks/s |
| 1 000 docs | 3 000 | 0.146 | ~20 500 chunks/s |
| 5 000 docs | 15 000 | 0.792 | ~18 900 chunks/s |
| 10 000 docs | 30 000 | 1.680 | ~17 900 chunks/s |

Roughly linear. Re-ingestion of unchanged files is skipped via SHA-256 content
hashing (near-zero cost) — so a watcher re-running after every save only pays
for files that actually changed.

## 6. PostgreSQL (pgvector)

PostgreSQL numbers are captured manually — no CI service container yet (PG CI
is opt-in via GNOSIS_MCP_CI_PG). To reproduce:

```bash
docker run -d --rm --name gnosis-bench-pg -p 15432:5432 \
  -e POSTGRES_PASSWORD=pw -e POSTGRES_DB=gnosis_bench \
  pgvector/pgvector:pg15
sleep 3
PGPASSWORD=pw psql -h localhost -p 15432 -U postgres -d gnosis_bench \
  -c "CREATE EXTENSION IF NOT EXISTS vector;"

GNOSIS_MCP_DATABASE_URL="postgresql://postgres:pw@localhost:15432/gnosis_bench" \
  uv run gnosis-mcp init-db

# Then adapt bench_search.py or point your own workload at it.

docker stop gnosis-bench-pg
```

Expected ranges on the same laptop with network overhead dominating:

- 100 docs: ~3 500–4 000 QPS, p95 ~1–2 ms
- 1 000 docs: ~1 500–2 000 QPS, p95 ~3–5 ms
- 10 000 docs: ~600–900 QPS, p95 ~8–15 ms (HNSW index dominates)

PostgreSQL pulls ahead of SQLite once the corpus crosses ~50 000 chunks and
hybrid search is active — HNSW scales sub-linearly while sqlite-vec performs a
full scan.

## Regression gates

Benchmarks are run locally by the maintainer before each release (they are
explicitly excluded from CI via the bench pytest marker so PR feedback
stays fast). A >10 % regression in any of the following blocks a release:

- QPS on 100- and 1 000-doc corpora
- p95 latency on the scale curve
- Hit Rate@5 on the eval cases
- Ingest throughput

Automating this (a scheduled workflow that runs the bench suite and posts
numbers to a dashboard) is a v0.12 goal — tracked in the release plan.
