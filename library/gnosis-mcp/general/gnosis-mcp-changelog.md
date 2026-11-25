---
title: "Changelog"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-2.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog.

All notable changes to gnosis-mcp are documented here.

Format follows [Keep a Changelog](https://keepachangelog.com/).
Versioning follows [Semantic Versioning](https://semver.org/) (pre-1.0).

## [Unreleased]

### Added
### Changed
### Fixed
### Security

## [0.17.5] - 2026-09-11

### Added

### Changed

### Fixed

- A section's own heading was not indexed once the section grew past the
  chunk size. _split_section_by_subheadings began its chunks at the first
  sub-heading, so content[:first_match] — the parent heading and every
  paragraph introducing the sub-sections — became no chunk at all. The effect
  was invisible in the obvious check: the corpus still answered questions about
  the section's _contents_, yet a search phrased as the section's own name
  returned nothing, because no chunk contained that heading. It took a document
  written, ingested, embedded, and still unfindable by any phrasing to surface
  it. Measured old-vs-new chunking of the knowledge root: 141 of 245 ingested
  files, 1035 chunks of heading and intro prose restored. The fix mirrors the
  document-level preamble chunk one level down, at every sub-heading level, and
  is covered by test_h2_head_and_intro_before_first_h3_are_retained.

### Security

## [0.17.4] - 2026-09-11

### Added

- gnosis-mcp usage — what this corpus was asked, what it served, and what
  it could not answer, over a window (--days, default 30): calls, misses,
  documents served, indexed documents no query has ever surfaced, and the split
  by tool, by client, and per document. --json emits the whole report.
- A missed search is now a logged row. When search_docs matches nothing it
  is recorded with an empty file_path — the index saying "nothing here", with
  the query that asked. usage ranks misses; every reader of the ledger that
  treats rows as documents (get_top_accessed, get_context) skips them.

### Changed

### Fixed

- Postgres access logs silently lacked client and token attribution.
  search_access_log was created without tokens_returned, tokens_baseline
  or client, and CREATE TABLE IF NOT EXISTS cannot add a column to a table
  that already exists — so on any Postgres install the ledger kept logging
  without them, savings reported zeros, and doctor's per-client evidence
  could never fill in. The DDL now carries the columns and init-db retrofits
  them onto an existing table (ADD COLUMN IF NOT EXISTS), mirroring what
  SQLite already did.
- scripts/update-arch-sums.sh now polls for the PyPI sdist instead of fetching
  once. On 0.17.3 the single fetch 404'd against a file CDN that was still
  replicating, the release job failed, and the Arch sha pull request was never
  opened.

### Security

## [0.17.3] - 2026-09-11

Files that live on disk but shouldn't be searchable can now be excluded at
ingest time — and an exclude added later actually removes what was already
indexed.

### Added

- GNOSIS_MCP_INGEST_EXCLUDE — comma-separated root-relative path prefixes
  (.internal/audit-logs/ excludes a directory, llms-full.txt one file) that
  ingest, diff and prune skip. prune treats an excluded file as _not on
  disk_, so documents indexed before the exclude was configured are deleted on
  the next prune instead of staying searchable forever — the startup scan
  skips them from then on, so nothing else would ever revisit those rows.
- The watcher prunes when a tracked file is deleted. Previously a deleted
  file kept its chunks until someone ran prune by hand.

### Changed

### Fixed

### Security

## [0.17.2] - 2026-09-11

get_context answered with the wrong search — or none at all — when you gave
it a topic.

### Fixed

- get_context with a topic ran keyword-only search (MCP tool and
  GET /api/context), so a natural-language topic — the way the argument is
  documented — matched no tsvector terms and returned []. Both paths now
  auto-embed the topic into query_embedding exactly as search_docs /
  GET /api/search do, keeping the same degrade-to-keyword behaviour when the
  embeddings extra or model is unavailable.
