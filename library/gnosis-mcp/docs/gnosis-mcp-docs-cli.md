---
title: "CLI Reference"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/cli.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use CLI Reference."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli-2.md
---

# CLI Reference

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/cli.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use CLI Reference.

Every subcommand of gnosis-mcp. All commands honour GNOSIS_MCP_* env
vars (see [config.md](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config.md)) — flags override env.

## Quick map

| Command                             | Purpose                                                                |
| ----------------------------------- | ---------------------------------------------------------------------- |
| serve                   | Start the MCP server (stdio / HTTP).                                   |
| init-db               | Create tables, indexes, triggers.                                      |
| ingest                 | Ingest local files (md / txt / ipynb / toml / csv / json / rst / pdf). |
| prune                   | Delete chunks whose source file is gone.                               |
| ingest-git         | Index a git repo's commit history.                                     |
| crawl                   | Crawl a documentation website and ingest pages.                        |
| search                 | Run a search from the command line (sanity check).                     |
| embed                   | Backfill embeddings for NULL rows.                                     |
| stats                   | Print doc / chunk / embedding / access counts.                         |
| export                 | Dump documents as JSON, markdown, or CSV.                              |
| diff                     | Dry-run re-ingest: show what would change.                             |
| check                   | Verify DB connection, schema, and extensions.                          |
| setup                   | Wire the server into the MCP clients on this machine.                  |
| doctor                 | Check the DB, the client wiring, and whether anything calls it.        |
| cleanup               | Purge old access-log rows.                                             |

## Quick map (cont. 1)

| Command                             | Purpose                                                                |
| ----------------------------------- | ---------------------------------------------------------------------- |
| fix-link-types | One-off migration for pre-0.10 git-history links.                      |
| eval                     | Retrieval-quality harness (Hit@K, MRR, Precision@K).                   |
| savings               | Token-savings ledger from the access log.                              |
| usage                   | What was asked, what was served, and what was missed.                  |
