---
title: "Ingest"
category: skills
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/ingest/SKILL.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Ingest."
relates_to:
  - by-subject/gnosis-mcp/skills/gnosis-mcp-skills-ingest-skill-2.md
---

# Ingest

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/ingest/SKILL.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Ingest.

One skill that covers every way to get content into gnosis-mcp. Routes
based on $ARGUMENTS:

- Path to a directory / file → local file ingest
- git <repo> → git-history ingest
- crawl <url> → web-crawl ingest
- reingest → full reset + re-ingest from the default path
- prune <path> → delete DB chunks whose source is gone

## Action: $ARGUMENTS

## ingest <path> — local files

Default entry point. Handles .md, .txt, .ipynb, .toml, .csv,
.json (+ .rst / .pdf if those extras are installed).

### First-time ingest

```bash
gnosis-mcp ingest ./docs --embed
```

- --embed runs the bundled ONNX embedder (requires [embeddings]
  extra). Without it you get keyword-only search — usually enough for
  dev-doc corpora (see bench-experiments), but --embed costs nothing
  on a first ingest and enables hybrid later if you want it.
- Incremental: every file's content hash is stored, so re-running only
  processes changed files. Use --force to re-ingest regardless.

### Chunk size

Default is 2000 characters (~600 tokens) — peak of the Feb 2026
sweep on a real dev-docs corpus. Override per-ingest or globally:

```bash
# This invocation only
GNOSIS_MCP_CHUNK_SIZE=1500 gnosis-mcp ingest ./docs --embed

# Persistent (put in shell profile)
export GNOSIS_MCP_CHUNK_SIZE=3000   # long-form blogs / ADRs
```

If you're unsure, run /gnosis:tune to sweep sizes against your own
golden queries.

### Reorganized your knowledge folder

Files moved, deleted, renamed. Pick one:

```bash
# Safest: re-ingest + drop chunks for files that no longer exist
gnosis-mcp ingest ./docs --embed --prune

# Nuclear: drop everything first, then re-ingest
gnosis-mcp ingest ./docs --embed --wipe

# Preview what prune would delete
gnosis-mcp prune ./docs --dry-run
```

By default --prune leaves *crawled* URLs alone (since those don't
correspond to local files). Add --include-crawled if you want those
gone too.

## ingest git <repo> — git commit history

Indexes each file's commit history as a searchable markdown document.
Lets your agent answer "why does this code exist" queries.

```bash
gnosis-mcp ingest-git /path/to/repo --since 6m --embed
```

Common flags:

| Flag | Effect |
|---|---|
| --since 6m / --since 2025-01-01 | Window of commits to include |
| --until 2026-03-01 | Upper bound |
| --author "alice@" | Filter by author name or email substring |
| --max-commits 20 | Commits per file, most recent first (default 10) |
| --include "src/**" | Glob filter on touched files |
| --exclude "*.lock,package.json" | Skip noisy files |
| --merges | Include merge commits (excluded by default; takes no value) |

Each indexed doc's file_path is git-history/<original-path>.md.
Cross-file co-edits generate git_co_change edges; source-file
references get git_ref. Query them via
mcp__gnosis__search_git_history (or filter mcp__gnosis__get_related
by relation_type=git_co_change).

Re-run ingest-git whenever your history grows past the window you
already indexed.
