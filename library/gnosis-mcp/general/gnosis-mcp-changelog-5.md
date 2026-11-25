---
title: "Changelog: [0.16.1] - 2026-09-10"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: [0.16.1] - 2026-09-10."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-4.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-6.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: [0.16.1] - 2026-09-10.

## [0.16.1] - 2026-09-10

### Added

- --include-generated on prune and ingest, the opt-in for pruning generated
  documents (currently git history). See Fixed.

### Changed

- Two chunk_index-level behaviours from 0.16.0 need a _forced_ re-ingest to
  reach an existing corpus; the 0.16.0 entry now spells out --force and the
  embed pass that must follow it.

### Fixed

- prune deleted generated documents. prune <root> deletes every document
  whose file_path is not a file under that root, and only absolute paths and
  URLs were excluded from consideration — so a _relative_ path that no file can
  back, which is precisely what a generating ingester writes, looked stale.
  Pruning a knowledge root reported "Would prune 431 stale document(s)": the
  entire git-history corpus. Since the README recommends
  gnosis-mcp ingest ./docs --prune after re-organizing a folder, and --prune
  runs this same code, the documented cleanup path destroyed them.
  Generated documents are now out of scope unless --include-generated is
  passed. Nothing else about pruning changed: files genuinely deleted from the
  root are still removed, and that is covered by a test so the guard cannot
  quietly disable the feature.
- The "no stale documents" message claimed everything in the database existed on
  disk. It reports how many documents were in scope for that root instead, which
  is the only claim the check can support.

### Security

## [0.16.0] - 2026-09-10

This release comes out of a full feature retest of v0.15.0 — every CLI
subcommand, MCP tool, resource and REST route exercised against isolated
databases — plus the first contribution from outside the project (see Fixed).
Several defects were only reachable because the retest used a corpus and a
configuration the author had never tried.

## Added

- rerank_score reaches the client. Reranking reordered results but the
  score it computed never left the server, so a reranked result set shipped
  retrieval scores that contradicted the order the caller was reading. category
  is passed through with it, and only when present.
- serve probes the configured reranker at startup — a HEAD request, instant
  when the model is cached, never fatal — so an unfetchable model is reported
  rather than silently degrading every search.
- Per-invocation guidance from the CLI: eight subcommands now answer a
  never-initialized database with one line naming gnosis-mcp init-db and
  gnosis-mcp ingest <path> instead of a raw driver traceback.
