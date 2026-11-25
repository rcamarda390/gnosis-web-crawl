---
title: "CLI Reference: ingest-git"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/cli.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use CLI Reference: ingest-git."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli-3.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli-5.md
---

# CLI Reference

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/cli.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use CLI Reference: ingest-git.

## ingest-git

Ingest commit history as searchable documents. One markdown doc per file,
listing the latest commits that touched it. Cross-file co-edit links get
git_co_change; source-file mentions get git_ref.

```bash
gnosis-mcp ingest-git REPO
    [--since WHEN] [--until WHEN] [--author SUB]
    [--max-commits N]
    [--include GLOB] [--exclude GLOB]
    [--merges]
    [--dry-run] [--force] [--embed]
```

| Flag                     | Description                                                  |
| ------------------------ | ------------------------------------------------------------ |
| --since, --until     | Date windows. 6m / 2w / 2025-01-01 all work.           |
| --author               | Filter by author name or email substring.                    |
| --max-commits          | Max commits per file, most recent first. Default 10.       |
| --include, --exclude | Glob filters on the file set.                                |
| --merges               | Include merge commits (excluded by default). Takes no value. |

## crawl

Crawl a documentation website and ingest pages as markdown. Deferred
imports — requires pip install gnosis-mcp[web].

```bash
gnosis-mcp crawl URL
    [--sitemap] [--depth N]
    [--include GLOB] [--exclude GLOB]
    [--max-urls N]
    [--dry-run] [--force] [--embed]
```

| Flag                      | Description                                                                          |
| ------------------------- | ------------------------------------------------------------------------------------ |
| --sitemap               | Discover URLs via sitemap.xml. Best for large doc sites.                           |
| --depth                 | BFS link-crawl depth when --sitemap is off. Default 1; ignored with --sitemap. |
| --include / --exclude | Path glob filters.                                                                   |
| --max-urls              | Maximum number of URLs to crawl. Default 5000.                                     |
| --force                 | Ignore the ETag / Last-Modified / hash cache.                                        |

Caching. A JSON sidecar at ~/.local/share/gnosis-mcp/crawl-cache.json
stores ETag and hash metadata so subsequent crawls can skip unchanged pages
via conditional requests.

robots.txt. Respected. Same-host redirect on robots.txt is treated as
disallow to block redirect-based spoofing.

## search

Quick retrieval sanity check from the shell.

```bash
gnosis-mcp search "your query" [-n 10] [-c guides] [--embed]
```

| Flag               | Description                                                       |
| ------------------ | ----------------------------------------------------------------- |
| -n, --limit    | Max results (default 5).                                        |
| -c, --category | Filter by category.                                               |
| --embed          | Auto-embed the query for hybrid search (needs an embed provider). |

## embed

Backfill embeddings for chunks where embedding IS NULL.

```bash
gnosis-mcp embed
    [--provider {openai,ollama,custom,local}]
    [--model NAME] [--batch-size N] [--dry-run]
```

Flags override the GNOSIS_MCP_EMBED_* env vars.

## stats

Print a snapshot: doc count, chunk count, coverage of embeddings, top
categories, access-log size.

```bash
gnosis-mcp stats
```

## export

Dump documents for external pipelines.

```bash
gnosis-mcp export [-f {json,markdown,csv}] [-c CATEGORY]
```

JSON output is a stream of {file_path, title, category, content, ...}
objects — friendly for piping into jq.

## diff

Dry-run re-ingest: show which files would be re-chunked and which would
skip (hash match).

```bash
gnosis-mcp diff PATH
```
