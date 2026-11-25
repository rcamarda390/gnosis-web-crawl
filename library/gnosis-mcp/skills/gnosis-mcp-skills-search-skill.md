---
title: "Search"
category: skills
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/search/SKILL.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Search."
relates_to:
  - by-subject/gnosis-mcp/skills/gnosis-mcp-skills-search-skill-2.md
---

# Search

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/search/SKILL.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Search.

Front-end for the search_docs and search_git_history MCP tools.
Formats results and picks the right variant based on flags.

## Usage

```
/gnosis:search billing credits                # keyword
/gnosis:search --semantic webhook processing  # hybrid
/gnosis:search --category guides deployment   # category filter
/gnosis:search --git fix authentication bug   # git history
/gnosis:search --limit 10 whatever            # more results
```

## Query: $ARGUMENTS

## Default — keyword search

Call mcp__gnosis__search_docs(query=$QUERY, limit=8).

Format as a compact table:

| # | Score | Title | Path |
|---|---|---|---|
| 1 | 0.049 | Auth Guide | curated/guides/auth.md |
| 2 | 0.032 | JWT reference | docs/architecture/jwt.md |

Below the table, for top 3: one-line snippet from the matched chunk.

### If results are empty or weak (all scores < 0.005)

Probably one of:

1. Corpus not indexed — suggest /gnosis:ingest ./docs to the user.
   Confirm with gnosis-mcp stats (0 docs = nothing indexed).
2. Query too specific — broaden. "shopify webhook idempotency 402
   error 2024" may return nothing; "shopify webhook" will find the
   runbook that links to the detail.
3. Path mismatch — some users name docs with abbreviations
   (auth.md) but query with full words ("authentication"). Ingest
   likely extracted better titles (H1) than the filename; search by
   concept, not filename.

## --semantic — hybrid search

For paraphrase-heavy queries where keyword overlap is low. Same tool,
different parameters:

```
mcp__gnosis__search_docs(
  query=$QUERY,
  query_embedding=<auto-embedded by server if embed provider is set>,
  limit=8
)
```

If GNOSIS_MCP_EMBED_PROVIDER is set server-side, the server embeds
the query in-process — no client-side work needed.

### Reality check

On vocabulary-matched corpora (your queries use the same words as
your docs — normal for dev docs), hybrid often produces identical
rankings to keyword. The vector arm runs, adds ~4 ms latency, and
changes nothing. If --semantic doesn't improve quality on a corpus
you've tuned, leave it off.

On paraphrase-heavy corpora (finance Q&A, customer-support
tickets, medical), hybrid can beat keyword by 5-10 nDCG points.

Run /gnosis:tune full to measure which side of the line your corpus
sits on.

## --category — category filter

Restrict to one category (useful when your corpus mixes architecture
docs with customer-facing docs and you only want one):

```
mcp__gnosis__search_docs(query=$QUERY, category="guides", limit=8)
```

Discover valid categories via mcp__gnosis__get_graph_stats or
gnosis-mcp stats — they show top categories by doc count.

## --git — commit history

Separate index, populated by gnosis-mcp ingest-git. Answers "why
does this code exist" questions.

```
mcp__gnosis__search_git_history(
  query=$QUERY,
  limit=5,
  author="...",       # optional substring match on name/email
  since="2025-06-01", # optional YYYY-MM-DD
  until="2026-01-01", # optional
  file_path="src/..." # optional single-file restriction
)
```

Result format: commit_sha | date | author | summary | touched_files.

If no results: commit history isn't indexed yet. Tell the user to run
gnosis-mcp ingest-git /path/to/repo --since 6m --embed.
