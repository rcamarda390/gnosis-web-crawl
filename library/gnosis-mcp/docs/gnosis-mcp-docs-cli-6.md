---
title: "CLI Reference: fix-link-types"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/cli.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use CLI Reference: fix-link-types."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli-5.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli-7.md
---

# CLI Reference

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/cli.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use CLI Reference: fix-link-types.

## fix-link-types

One-off migration. Pre-0.10 git-history docs used generic relates_to
edges; this command re-classifies them as git_co_change / git_ref so
get_graph_stats() can separate curated links from the noisier git-derived
ones. Safe to run multiple times.

```bash
gnosis-mcp fix-link-types
```

## eval

Retrieval-quality smoke test. Reports Hit@K, MRR, and Precision@K (K = 5).

```bash
gnosis-mcp eval [--json]
```

Read this before trusting the numbers. eval does _not_ query your
corpus. It builds a fixed fixture — the hardcoded SAMPLE_DOCS /
SAMPLE_GIT_HISTORY_DOCS lists plus tests/eval/cases.json — in a
temporary SQLite database, and ignores GNOSIS_MCP_DATABASE_URL entirely.
The same numbers come out whatever you have indexed, so treat eval as a
regression check on the harness and a worked example of the metric
definitions, not as a measurement of your docs.

It also needs the repository checkout: it imports the fixtures from
tests/eval/, so a plain pip install (no tests/ directory) exits 1
with an install-from-source hint.

--json emits the metrics only, suitable for piping into CI dashboards:

```json
{
  "cases": 10,
  "hit_rate_at_k": 1.0,
  "mrr": 1.0,
  "mean_precision_at_k": 0.75,
  "k": 5
}
```

Measuring your own corpus. Use the real-corpus benchmark, which ingests
an arbitrary docs tree and scores it against your own golden queries:

```bash
python tests/bench/bench_real_corpus.py \
    --corpus /path/to/docs \
    --golden tests/bench/golden-knowledge.jsonl
```

--corpus is the markdown root to ingest; --golden is a JSONL file of
{"query": "...", "expected_paths": ["docs/x.md"]} lines. --modes,
--k, --rerank-n, --title-prepend, and --chunk-size let you compare
configurations. Unlike eval, this one reports nDCG@10 as well.

## savings

```bash
gnosis-mcp savings [--days N] [--json]
```

What the access log says your agents saved by searching this corpus instead of
reading whole documents: tool calls, tokens returned, the baseline those same
queries would have cost as full reads, and the resulting ratio — broken down per
tool, over the last --days (default 30). --json emits the same numbers for
scripting.

The ledger is written by search_docs (its top three hits) and get_doc. Turn it
off with GNOSIS_MCP_ACCESS_LOG=false, and purge it with
cleanup.

## usage

```bash
gnosis-mcp usage [--days N] [--limit N] [--json]
```

Who consulted this corpus, what they were served, and what they asked that it
could not answer — over the last --days (default 30), ranking the top --limit
(default 10) documents and misses.

| Section        | What it tells you                                             |
| -------------- | ------------------------------------------------------------- |
| Calls / Misses | Volume, and the share of queries that matched nothing.        |
| Docs served    | Distinct documents returned in the window.                    |
| Never accessed | Indexed documents no query has ever surfaced, vs. the total.  |
| By tool        | search_docs vs get_doc — how agents actually read.        |
| By client      | Which MCP clients made the calls (see below).                 |
| Top documents  | Most-served paths — the corpus's real centre of gravity.      |
| Misses         | Queries logged with no hits: the index saying "nothing here". |

A miss is a search_docs call that matched nothing. It is recorded with an
empty file_path so it can never be mistaken for a served document; usage
ranks misses while [get_context](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-tools.md) and everything else that reads the
ledger as document usage skip them.

By client names the MCP client from the session's initialize handshake
(e.g. claude-code/2.1.263). Rows logged before the client column existed, or
by callers that send no client info, show up as unattributed — usage prints a
note rather than guessing.

The report reads the same access log as savings: both need
GNOSIS_MCP_ACCESS_LOG on (the default), and windowed data is only as old as the
last cleanup. --json emits the whole report for scripting.
