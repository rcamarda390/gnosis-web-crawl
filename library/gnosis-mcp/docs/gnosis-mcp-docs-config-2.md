---
title: "Configuration Reference: GNOSIS_MCP_INGEST_EXCLUDE"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/config.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Configuration Reference: GNOSIS_MCP_INGEST_EXCLUDE."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config-3.md
---

# Configuration Reference

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/config.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Configuration Reference: GNOSIS_MCP_INGEST_EXCLUDE.

## GNOSIS_MCP_INGEST_EXCLUDE

Default empty (exclude nothing). Comma-separated root-relative POSIX path
prefixes.

Files matching an entry are skipped by ingest, diff and prune. A
trailing slash excludes a whole directory (".internal/audit-logs/"); a bare
entry excludes one file ("llms-full.txt"). The exclusion counts as "not on
disk" for prune, so a file that was indexed _before_ the exclude was
configured is removed on the next prune instead of lingering searchable.

Use this for files that exist on disk but are not documentation — raw audit
logs, generated full-text dumps:

```bash
GNOSIS_MCP_INGEST_EXCLUDE=".internal/audit-logs/,llms-full.txt" \
  gnosis-mcp serve --watch /path/to/knowledge
gnosis-mcp prune /path/to/knowledge   # one-time: drop what was indexed earlier
```

An explicitly empty value (GNOSIS_MCP_INGEST_EXCLUDE=) means "exclude
nothing" and is distinct from unset.

## GNOSIS_MCP_SEARCH_LIMIT_MAX

Default 20. Minimum 1.

Hard ceiling for the limit param on search_docs. Clients can ask for
larger numbers but get clamped.

## GNOSIS_MCP_MAX_QUERY_CHARS

Default 10_000.

Rejects pathological queries early. Legitimate semantic queries are rarely
over a couple hundred characters.

## GNOSIS_MCP_RRF_K

Default 60.

Constant in the Reciprocal-Rank-Fusion formula used by hybrid search:
score = Σ 1 / (k + rank_i). Higher k flattens the rank curve and lets
vector scores contribute more relative to BM25. Typical values are 30–120.

## GNOSIS_MCP_COLLAPSE_BY_DOC

true | false — default false.

Post-processes the top-K results to keep at most one chunk per document (its
highest-scoring one), so a single popular document cannot fill the whole result
list. Opt-in so result shapes stay stable for existing callers.

## GNOSIS_MCP_FTS5_TITLE_WEIGHT / GNOSIS_MCP_FTS5_CONTENT_WEIGHT

Floats — defaults 10.0 and 1.0. _SQLite only._

The bm25() column weights, i.e. how much a title match counts against a body
match. The defaults keep the historical 10:1 ratio; set both to 1.0 for uniform
scoring.

## GNOSIS_MCP_MMR_LAMBDA

Float — default 1.0 (disabled).

Below 1.0, the top-K candidates are re-ranked with Maximal Marginal Relevance
(Carbonell & Goldstein, 1998) to trade relevance for diversity: 1.0 is pure
relevance, 0.0 pure diversity, and 0.6 a common middle ground for developer
docs. Requires an active embedder — it falls back to the original order when
embedding fails.

## GNOSIS_MCP_SEARCH_FUNCTION

_(Postgres only.)_ Name of a user-defined function that search_docs delegates
to instead of the built-in path — useful for plugging in experimental ranking
without forking the server. It is called as:

```sql
SELECT * FROM your_function(
  p_query_text := $1::text,  p_embedding := $2::vector,
  p_categories := $3::text[], p_limit     := $4::integer)
```

p_embedding is NULL when no embedding is available and p_categories is
NULL unless a category filter is set, so give both defaults. It must return the
same columns as the built-in search functions:
`(file_path text, title text, content text, category text,
combined_score double precision)`.

## Embeddings

### GNOSIS_MCP_EMBED_PROVIDER

local | openai | ollama | custom — unset by default (no auto-embedding).

- local — ONNX Runtime CPU inference. Requires the [embeddings] extra.
- openai — OpenAI-compatible HTTP API.
- ollama — an Ollama-compatible HTTP API.
- custom — any OpenAI-schema HTTP endpoint (set GNOSIS_MCP_EMBED_URL).

### GNOSIS_MCP_EMBED_MODEL

Model name. The general default is text-embedding-3-small (OpenAI, 1536-dim).
When GNOSIS_MCP_EMBED_PROVIDER=local, the default switches to
MongoDB/mdbr-leaf-ir (384-dim, 23 MB quantized, Apache 2.0, auto-downloaded
on first run with an HTTPS + SHA-256 checksum assertion).

### GNOSIS_MCP_EMBED_DIM / GNOSIS_MCP_EMBEDDING_DIM

Output dimension. Both spellings accepted. When unset, the server asks the
provider to report it once at start-up.

### GNOSIS_MCP_EMBED_URL

Custom / remote provider endpoint (OpenAI-schema /embeddings POST).

### GNOSIS_MCP_EMBED_API_KEY

Bearer token for the remote provider.

### GNOSIS_MCP_EMBED_BATCH_SIZE

Default 50. Minimum 1. Balances provider rate limits against ingest
throughput.
