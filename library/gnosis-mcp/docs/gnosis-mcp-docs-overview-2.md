---
title: "Documentation: Ingestion"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/overview.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Documentation: Ingestion."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-overview.md
---

# Documentation

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/overview.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Documentation: Ingestion.

## Ingestion

- Files (ingest) — .md, .txt, .ipynb, .toml, .csv, .json out
  of the box; .rst + .pdf via extras.
- Git history (ingest-git) — one doc per source file, listing the
  commits that touched it. Cross-file co-edit links become
  git_co_change edges.
- Web crawl (crawl) — sitemap or BFS, robots-aware, HTML → markdown via
  trafilatura.
- Watch mode (serve --watch) — mtime-poll + debounce, auto-re-embeds
  changed chunks.

All ingesters hash content — unchanged files are skipped on re-run.

## Search

- Keyword — FTS5 on SQLite, tsvector on Postgres. BM25-ranked.
- Vector — sqlite-vec (SQLite) or pgvector HNSW (Postgres). Cosine
  similarity.
- Hybrid — both fused with Reciprocal Rank Fusion
  (score = Σ 1 / (k + rank_i); tune k via GNOSIS_MCP_RRF_K). RRF
  handles incompatible score scales correctly; linear-weighting does not.
- Rerank — optional ONNX cross-encoder (22 M params) that re-scores
  the top candidates. Off by default. ~20 ms added latency.

## Knowledge graph

Every document gets edges:

- related from frontmatter relates_to:
- Typed edges from the relations: frontmatter block (17 types —
  prerequisite, depends_on, summarizes, extends, replaces,
  audited_by, implements, tests, example_of, references, and
  inverses).
- content_link from markdown [text](https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/file.md) and `[[wikilinks]]`.
- git_co_change, git_ref from ingest-git.

get_related(path, depth) walks the graph up to depth 3. get_graph_stats
reports orphans, hubs, and edge-type distribution.

## Write tools

Off by default. Set GNOSIS_MCP_WRITABLE=true to unlock upsert_doc,
delete_doc, update_metadata. Write tools fire a fire-and-forget
webhook (SSRF-guarded) so downstream caches can invalidate.

## Security-first defaults

- Write tools gated (GNOSIS_MCP_WRITABLE=false by default).
- Bearer auth comparison is timing-safe.
- HuggingFace model downloads enforced HTTPS + SHA-256 checksums.
- Webhook targets refuse private / loopback / link-local / multicast IPs
  unless explicitly allowed.
- robots.txt cross-host redirects treated as disallow.
- Content size caps on upsert_doc; query length caps on search_docs.
- Every SQL identifier validated at config-time against
  ^[a-zA-Z_][a-zA-Z0-9_]*$.

## What next

- Pick a backend: [SQLite or Postgres?](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config.md) — the default is
  fine until you need concurrent writers.
- Pick an embedding provider: [local ONNX, or remote?](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config.md) —
  local is private and free.
- Decide whether to enable reranking: see
  [rerank flag](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config.md). Off by default; turn on if your
  recall-at-top-k matters.
- Wire your editor: [llms-install.md](by-subject/gnosis-mcp/general/gnosis-mcp-llms-install.md).

For anything not covered: open an issue or read the source — it is ~4 k
LOC across 10 modules, fully type-hinted.
