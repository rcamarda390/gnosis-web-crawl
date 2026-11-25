---
title: "Status"
category: skills
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/status/SKILL.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Status."
relates_to:
  - by-subject/gnosis-mcp/skills/gnosis-mcp-skills-status-skill-2.md
---

# Status

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/status/SKILL.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Status.

Diagnostic for "something is wrong with gnosis-mcp". Produces a
compact report the user can screenshot and paste in an issue.

## Usage

```
/gnosis:status              # Full check — connectivity + schema + stats + common failure modes
/gnosis:status quick        # Just connectivity
/gnosis:status stats        # Document / chunk / embedding counts
/gnosis:status diag         # Extended diagnostics (used when something is wrong)
```

## Mode: $ARGUMENTS

## Step 1 — connectivity

Preferred path: the MCP itself. If mcp__gnosis__* tools respond, the
server is up and MCP is wired correctly.

```
mcp__gnosis__get_graph_stats()
```

If that returns data, skip to Step 2.

### MCP tool not available

Two common causes:

1. Server not running — for stdio transport, the MCP client should
   auto-spawn the server. If not: check the client's MCP config
   (.mcp.json for Claude Code, .cursor/mcp.json for Cursor, and so on),
   confirm gnosis-mcp is on PATH.
2. Server running, but client not connected — restart the editor
   once MCP config is correct.

Direct CLI check (works independent of MCP wiring):

```bash
gnosis-mcp check
```

Expected output:

```
Backend: sqlite (SQLite 3.46.0)
Database: /home/<you>/.local/share/gnosis-mcp/docs.db
chunks_table_exists: true (1742 rows)
fts_table_exists:    true
sqlite_vec:          true
vec_table_exists:    true (1742 rows)
links_table_exists:  true (812 rows)
embeddings_coverage: 100.0%
```

If check itself returns errors, stop here — the server can't talk to
its own database. Likely causes:

- DB file doesn't exist → gnosis-mcp init-db
- DB schema old → gnosis-mcp init-db (idempotent, adds any new columns)
- SQLite extension missing (sqlite_vec: false) → pip install 'gnosis-mcp[embeddings]'

## Step 2 — corpus stats

```
mcp__gnosis__get_graph_stats()
```

Report in a compact block:

```
Docs:       412
Chunks:     1,247   (avg 3.0 per doc at current chunk_size)
Orphans:    18      (docs with no graph edges)
Top hubs:
  README.md        37 links
  docs/tools.md    24 links
  docs/config.md   19 links

Edge types:
  related           612
  content_link      410
  git_co_change     225
```

### Reading the signal

- 0 docs: nothing indexed — tell the user to
  gnosis-mcp ingest ./docs
- docs > 0 but chunks == 0: schema drift; gnosis-mcp init-db
  followed by a re-ingest
- avg chunks per doc > 15: either your chunk size is too small
  (default is 2000 chars; check GNOSIS_MCP_CHUNK_SIZE) or your docs
  are huge
- orphans > 40 % of total: graph is flat; users aren't using
  relates_to: frontmatter or [markdown](https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/status/links.md)
- edge distribution heavily git_co_change: the curated knowledge
  is thin; git ingest is dominating. Consider pruning git history
  with --since 3m or removing ingest-git

## Step 3 — embeddings

```bash
gnosis-mcp stats
```

Look for:

```
Chunks with NULL embeddings: 0  ✓
```

If non-zero, embeddings are partial. Fix:

```bash
gnosis-mcp embed       # backfill the missing ones
```

If that command errors about a missing provider, the user doesn't have
the [embeddings] extra installed:

```bash
pip install 'gnosis-mcp[embeddings]'
```

## Step 4 — reranker (only if diag mode or user reports slow search)

```bash
python -c "from gnosis_mcp.rerank import get_reranker; get_reranker().score('test', ['test passage'])"
```

Failure modes:

- ImportError → [reranking] extra not installed
- HTTPError 401/404 on model download → model URL stale. If the
  default model returns 401, override:
  GNOSIS_MCP_RERANK_MODEL=cross-encoder/ms-marco-MiniLM-L6-v2
- First call takes 60+ s → model download in progress (check
  ~/.local/share/gnosis-mcp/rerankers/)

Reminder for users enabling reranking: our measurements show
MS-MARCO-class rerankers hurt dev-doc retrieval by ~27 nDCG@10.
Disable unless /gnosis:tune full confirms it helps on the user's
specific corpus.
