---
title: "Search: Reranker — off by default, and intentionally"
category: skills
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/search/SKILL.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Search: Reranker — off by default, and intentionally."
relates_to:
  - by-subject/gnosis-mcp/skills/gnosis-mcp-skills-search-skill.md
---

# Search

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/search/SKILL.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Search: Reranker — off by default, and intentionally.

## Reranker — off by default, and intentionally

gnosis-mcp ships a cross-encoder reranker under the [reranking] extra
and the GNOSIS_MCP_RERANK_ENABLED env var. Leave it off on
developer documentation unless you've measured that it helps on
*your* corpus.

Why: the bundled MS-MARCO MiniLM reranker (and every widely-available
alternative) is trained on web Q&A snippets. It has a stylistic prior
for prose-shaped passages and systematically down-ranks reference /
list / table content — exactly the shape of technical docs. Our
measurements on a real 558-doc developer-docs corpus:

```
keyword only:             nDCG@10 = 0.8702  p95 =    7 ms
keyword + MiniLM rerank:  nDCG@10 = 0.5674  p95 = 2920 ms  (-27 nDCG, 400× slower)
keyword + BGE rerank:     nDCG@10 = 0.5333  p95 = 15820 ms (-31 nDCG, 2400× slower)
```

If a user explicitly asks you to enable reranking, comply but warn
with the measured numbers. Point them at
[bench-experiments-2026-04-18](https://gnosismcp.com/doc/docs/bench-experiments-2026-04-18)
for the full trace and recommend /gnosis:tune full to check *their*
corpus first.

## Notes

- Keyword uses FTS5 (SQLite) or tsvector (Postgres). BM25-ranked.
- Hybrid fuses BM25 + cosine via Reciprocal Rank Fusion
  (GNOSIS_MCP_RRF_K, default 60).
- Results include score, file_path, title, category,
  chunk_index, content (truncated to
  GNOSIS_MCP_CONTENT_PREVIEW_CHARS, default 200).
- To see the full document: mcp__gnosis__get_doc(path=<file_path>).
- Max results per call: GNOSIS_MCP_SEARCH_LIMIT_MAX (default 20).
- Max query length: GNOSIS_MCP_MAX_QUERY_CHARS (default 10 000).

## See also

- /gnosis:ingest — populate the index
- /gnosis:tune — find your chunk-size / hybrid / rerank optimum
- /gnosis:manage related <path> — follow the link graph
- [Tools reference](https://gnosismcp.com/doc/docs/tools)
