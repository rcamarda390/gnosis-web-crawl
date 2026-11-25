---
title: "MCP Tools Reference"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/tools.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use MCP Tools Reference."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-tools-2.md
---

# MCP Tools Reference

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/tools.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use MCP Tools Reference.

gnosis-mcp exposes nine tools — six read, always advertised; three write,
gated behind GNOSIS_MCP_WRITABLE=true — and 3 resources over the Model
Context Protocol. The same API surface is available via stdio, streamable-HTTP, and
(opt-in) a REST mirror on the HTTP port.

Tools marked *read* are always available. Tools marked *write* require
GNOSIS_MCP_WRITABLE=true.

## search_docs

Keyword (FTS5/tsvector), hybrid (keyword + vector), or custom-function search.
The primary entry point for most agents.

Parameters

| Name              | Type             | Default | Description                                                       |
| ----------------- | ---------------- | ------- | ----------------------------------------------------------------- |
| query           | string         | —       | Search text. ≤ GNOSIS_MCP_MAX_QUERY_CHARS (default 10 000).     |
| category        | string         | null  | Filter by category column (e.g. "guides", "architecture").  |
| limit           | integer        | 5     | Max results. Clamped to GNOSIS_MCP_SEARCH_LIMIT_MAX (default 20). |
| query_embedding | list[float]    | null  | Pre-computed vector. Enables hybrid ranking via RRF.              |

Auto-embedding. When query_embedding is omitted and a local ONNX
provider is configured, gnosis-mcp embeds the query in-process and runs
hybrid search automatically.

Hybrid ranking. Hybrid search fuses BM25 (keyword) and cosine similarity
(vector) via Reciprocal Rank Fusion. The fusion constant is tunable:
GNOSIS_MCP_RRF_K (default 60). Higher K flattens the curve and lets
vector scores contribute more.

Returns

```json
[
  {
    "file_path": "guides/quickstart.md",
    "chunk_index": 0,
    "title": "Quickstart",
    "category": "guides",
    "content": "…preview…",
    "score": 0.0416
  }
]
```

Errors
- InvalidParams — query empty or over GNOSIS_MCP_MAX_QUERY_CHARS.

## get_doc

Reassemble a document's chunks in order.

Parameters

| Name         | Type       | Default | Description                                     |
| ------------ | ---------- | ------- | ----------------------------------------------- |
| path       | string   | —       | Document file_path (exact match).             |
| max_length | integer  | null  | Truncate body at N characters with a … suffix. |

Returns. A single object:

```json
{
  "file_path": "guides/quickstart.md",
  "title": "Quickstart",
  "category": "guides",
  "content": "# Quickstart\n\n…full body…",
  "chunks": 4
}
```

## get_related

Walk the document link graph — returns neighbours up to depth hops away.

Parameters

| Name              | Type     | Default | Description                                                    |
| ----------------- | -------- | ------- | -------------------------------------------------------------- |
| path            | string | —       | Starting document.                                             |
| depth           | int    | 1     | Hops. 1 = direct neighbours, 2 = their neighbours, up to 3. |
| relation_type   | string | null  | Filter by edge type (e.g. related, content_link, git_co_change). |
| include_titles  | bool   | false | Include title + category on each result.                   |

Edge types. gnosis-mcp derives edges from several sources:
- related — default relates_to: frontmatter
- Typed relations from the relations: frontmatter block
  (prerequisite, depends_on, summarizes, extends, replaces,
  audited_by, implements, tests, example_of, references, and
  their inverses)
- content_link — markdown [text](https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/path.md) links and `[[wikilinks]]`
- git_co_change — files co-edited in the same commit
- git_ref — source file reference in a commit history doc

Returns

```json
[
  { "source": "guides/quickstart.md", "target": "guides/ingest.md",
    "relation_type": "content_link", "hops": 1 }
]
```
