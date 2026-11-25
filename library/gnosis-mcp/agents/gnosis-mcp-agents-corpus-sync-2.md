---
title: "Corpus Sync: Playbook E — git commit history"
category: agents
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/corpus-sync.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Corpus Sync: Playbook E — git commit history."
relates_to:
  - by-subject/gnosis-mcp/agents/gnosis-mcp-agents-corpus-sync.md
  - by-subject/gnosis-mcp/agents/gnosis-mcp-agents-corpus-sync-3.md
---

# Corpus Sync

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/corpus-sync.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Corpus Sync: Playbook E — git commit history.

## Playbook E — git commit history

```bash
gnosis-mcp ingest-git /path/to/repo --since 12m --embed
```

Re-run periodically — maybe monthly via cron. Each run is
content-hash aware.

If the user's history is noisy (lots of auto-generated commits):

```bash
gnosis-mcp ingest-git /path/to/repo \
  --since 12m \
  --exclude "*.lock,package.json,package-lock.json,yarn.lock,Cargo.lock" \
  --embed
```

## Playbook F — chunk-size change

User ran /gnosis:tune, the peak is 2500 chars instead of the default
2000. Old chunks are the wrong shape.

```bash
export GNOSIS_MCP_CHUNK_SIZE=2500
gnosis-mcp ingest ./docs --embed --wipe   # --wipe because old chunks don't fit new size
gnosis-mcp stats
```

Encourage the user to make the env var persistent (shell profile or
systemd unit) so subsequent --watch re-ingests use it too.

## Playbook G — embedder change

User switched from local ONNX to OpenAI, or vice versa. Vectors are
dimensionally incompatible.

```bash
export GNOSIS_MCP_EMBED_PROVIDER=openai
export GNOSIS_MCP_EMBED_MODEL=text-embedding-3-small
export GNOSIS_MCP_EMBED_DIM=1536   # or 384 for local default

gnosis-mcp init-db                  # recreates vec table at new dim
gnosis-mcp ingest ./docs --embed --wipe
```

Any existing vectors get dropped and regenerated. Expensive — tell
the user upfront.

## Ground rules

- Never --wipe without explicit user confirmation. If they say
  "re-ingest", default to --prune, not --wipe. Confirm the
  distinction before running.
- Content hashing makes reruns cheap — don't over-engineer
  "incremental" loops, just run gnosis-mcp ingest again.
- --embed is required for hybrid search — if the user wants
  semantic retrieval, always include it on ingest. If it fails
  mid-run (e.g., out of memory), rerun gnosis-mcp embed to
  back-fill.
- Respect robots.txt on crawls — gnosis-mcp crawl enforces
  this; don't try to bypass.
- Don't crawl sites without explicit user OK — even public ones
  with permissive robots. Confirm URL + scope before kicking off a
  long crawl.
- Watch mode is better than cron for docs folders — recommend
  gnosis-mcp serve --watch ./docs … when a user describes a loop
  they're running manually.
- Tune chunk size per corpus — the v0.11 default of 2000 chars is
  the peak on our dev-docs benchmark, but if the user's corpus is
  API-reference-heavy, shorter chunks may win. Run /gnosis:tune
  when in doubt.

## Done, and what to return when a run fails

Always finish with:

```bash
gnosis-mcp stats                 # doc count, chunk count, embedding coverage
mcp__gnosis__get_graph_stats()   # link graph: orphans, hubs, edge counts
```

Done when the command exits 0 *and* both count lines are in your report
as before/after, matching the shape below. If the counts moved the wrong
way, say so — an exit code is not proof the corpus is correct.

```
Before: docs=412  chunks=1247  embeddings=1247/1247 (100%)
After:  docs=438  chunks=1351  embeddings=1351/1351 (100%)  Δ +26 docs, +104 chunks
```

- Command fails — quote the exact command and its stderr verbatim, then
  stop. Don't retry with different flags hoping for a different outcome.
- Missing extra — crawl needs [web] (httpx + trafilatura);
  --embed / embed need [embeddings]. Report the extra to install and
  stop. Keyword-only gnosis-mcp ingest <path> (no --embed) is the one safe
  fallback, and you must state that hybrid search stays unavailable until
  gnosis-mcp embed succeeds.
- Partial embed failure (e.g. OOM mid-run) — re-run gnosis-mcp embed to
  back-fill NULL embeddings, then re-check stats. Report both numbers.
- Crawl blocked (robots.txt, 4xx/5xx, redirect loop) — report the URL and
  the status. Never look for a bypass.
