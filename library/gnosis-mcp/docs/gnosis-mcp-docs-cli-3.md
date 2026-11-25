---
title: "CLI Reference: ingest (cont. 1)"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/cli.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use CLI Reference: ingest (cont. 1)."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli-2.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli-4.md
---

# CLI Reference

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/cli.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use CLI Reference: ingest (cont. 1).

## ingest (cont. 1)

| Flag                  | Description                                                                                                                                                                   |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| PATH                | File or directory to ingest.                                                                                                                                                  |
| --dry-run           | Show what would happen, write nothing.                                                                                                                                        |
| --force             | Re-ingest every file even if content hash matches.                                                                                                                            |
| --embed             | Generate embeddings for new/changed chunks (requires an embed provider).                                                                                                      |
| --prune             | After ingest, delete chunks whose source file is gone.                                                                                                                        |
| --wipe              | Delete every document first (full reset — the nuclear option).                                                                                                                |
| --include-crawled   | When pruning, also consider crawled URLs. Default is to leave them alone.                                                                                                     |

## ingest (cont. 2)

| Flag                  | Description                                                                                                                                                                   |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| --include-generated | When pruning, also consider generated documents such as git history. Default is to leave them alone — they have no file on disk, so pruning by root would always delete them. |

Supported formats

| Extension | Enabled by                          |
| --------- | ----------------------------------- |
| .md     | core                                |
| .txt    | core                                |
| .ipynb  | core (code + markdown cells joined) |
| .toml   | core                                |
| .csv    | core                                |
| .json   | core                                |
| .rst    | pip install gnosis-mcp[rst]       |
| .pdf    | pip install gnosis-mcp[pdf]       |

Frontmatter

Ingest extracts YAML frontmatter:

- title: — override first-H1 heuristic
- category:, audience:, tags: — metadata
- relates_to: — inline or list form, emits related edges
- relations: — typed-edge block (type: prerequisite etc.)

Body links ([text](https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/path.md), `[[wikilinks]]`) become content_link edges.

## prune

Delete chunks whose source file no longer exists on disk.

```bash
gnosis-mcp prune PATH [--dry-run] [--include-crawled] [--include-generated]
```

Safer than --wipe: only touches chunks whose file_path was a local file
under PATH and that file is gone. Crawled URLs are skipped unless you
pass --include-crawled. Generated documents (git history) are likewise kept unless
--include-generated is passed.
