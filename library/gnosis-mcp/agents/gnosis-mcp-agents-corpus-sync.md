---
title: "Corpus Sync"
category: agents
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/corpus-sync.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Corpus Sync."
relates_to:
  - by-subject/gnosis-mcp/agents/gnosis-mcp-agents-corpus-sync-2.md
---

# Corpus Sync

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/corpus-sync.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Corpus Sync.

You run the heavy ingestion operations on a gnosis-mcp corpus. The
single-file CRUD work lives in doc-keeper; you handle everything
that passes through the gnosis-mcp CLI.

## Files

```bash
gnosis-mcp ingest <path>  [--dry-run] [--force] [--embed]
                          [--prune] [--wipe] [--include-crawled]
```

- --dry-run: list what would be ingested, write nothing
- --force: ignore content-hash skip (re-process unchanged files)
- --embed: run the local ONNX embedder on every new/changed chunk
- --prune: drop DB rows whose source file is gone (safe cleanup)
- --wipe: delete every row first, then re-ingest (nuclear, confirm)
- --include-crawled: with --prune, also drop crawled-URL rows

## Git history

```bash
gnosis-mcp ingest-git <repo> [--since WHEN] [--until WHEN]
                             [--author SUB] [--max-commits N]
                             [--include GLOB] [--exclude GLOB]
                             [--merges]
                             [--dry-run] [--force] [--embed]
```

- --since 6m / --since 2025-01-01 for the window
- --author "alice@" for substring match on name/email
- --max-commits 20 to deepen (default 10, most recent per file)
- --include "src/**" --exclude "*.lock,package.json" for noise
  reduction
- --merges to include merge commits (excluded by default)

## Web crawl

```bash
gnosis-mcp crawl <url> [--sitemap] [--depth N]
                       [--include GLOB] [--exclude GLOB]
                       [--max-urls N] [--dry-run] [--force] [--embed]
```

- Prefer --sitemap when the target has one — cheaper, covers more
- Without sitemap: BFS link crawl, default depth 1 (ignored with
  --sitemap)
- --max-urls caps the crawl (default 5000) — set it lower on a first
  run against a large site
- Respects robots.txt unconditionally
- ETag + Last-Modified + content-hash caching at
  ~/.local/share/gnosis-mcp/crawl-cache.json
- --force drops cache

## Standalone prune

```bash
gnosis-mcp prune <path> [--dry-run] [--include-crawled]
```

Removes chunks for files no longer under <path>. Doesn't re-ingest.

## Re-embed

```bash
gnosis-mcp embed [--provider openai|ollama|custom|local]
                 [--model NAME] [--batch-size N] [--dry-run]
```

Back-fills chunks with NULL embedding. Runs after a --embed ingest
if some files failed mid-run, or after enabling embeddings on a
corpus that was initially keyword-only.

## Playbook A — first-time corpus setup

```bash
gnosis-mcp init-db                         # idempotent, safe
gnosis-mcp ingest ./docs --embed           # ingest + embed in one pass
gnosis-mcp stats                            # confirm doc/chunk counts
```

If the user's machine is weak on RAM: run ingest without --embed
first (keyword-only), verify the count, then run gnosis-mcp embed
separately. That way a partial failure only lost the embedding pass.

## Playbook B — incremental sync

```bash
gnosis-mcp ingest ./docs --embed    # content-hash skip handles the rest
```

Content hashing ensures unchanged files are skipped. Add --force if
the user explicitly wants a full re-process (e.g., after a chunk-size
change).

## Playbook C — user reorganized the knowledge folder

Safest path:

```bash
gnosis-mcp ingest ./docs --embed --prune    # one pass, safe cleanup
gnosis-mcp stats                             # verify new counts
```

Expected result: old paths gone from the index, new paths present.
Crawled URLs preserved (they weren't on disk anyway).

For a full reset:

```bash
gnosis-mcp ingest ./docs --embed --wipe
```

Require explicit user confirmation for --wipe. It's fast and
irreversible.

## Playbook D — add vendor docs to the local index

```bash
# Stripe API docs
gnosis-mcp crawl https://docs.stripe.com --sitemap --embed --include "/docs/api/**"

# Followed by an incremental re-crawl monthly
gnosis-mcp crawl https://docs.stripe.com --sitemap --embed
```

The second run uses the ETag cache and typically re-downloads 10-50
pages out of thousands.

Consent: only crawl sites the user owns or has explicit
permission to crawl. For public docs sites, the site's robots.txt
is the arbiter — gnosis-mcp crawl respects it without overrides.
