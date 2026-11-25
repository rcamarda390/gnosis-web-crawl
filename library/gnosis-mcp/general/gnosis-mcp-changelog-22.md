---
title: "Changelog: [0.7.0] - 2026-02-19"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: [0.7.0] - 2026-02-19."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-21.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: [0.7.0] - 2026-02-19.

## [0.7.0] - 2026-02-19

### Added

- Local ONNX embeddings via [embeddings] extra (onnxruntime + tokenizers + numpy)
- sqlite-vec hybrid search with Reciprocal Rank Fusion (RRF)
- gnosis-mcp embed CLI command for batch embedding backfill
- --embed flag on ingest and search commands
- Auto-embed queries when local provider configured (MCP server)

## [0.6.3] - 2026-02-18

### Added

- VS Code Copilot and JetBrains editor setup docs

## [0.6.2] - 2026-02-18

### Added

- MCP Registry badge and automated registry publish in CI

## [0.6.1] - 2026-02-18

### Added

- MCP Registry verification tag and server.json

## [0.6.0] - 2026-02-17

### Added

- SQLite as zero-config default backend (no PostgreSQL required)
- FTS5 full-text search with porter stemmer
- XDG-compliant default path (~/.local/share/gnosis-mcp/docs.db)
- gnosis-mcp check command for health verification

## [0.5.0] - 2026-02-16

### Added

- Embedding support: openai, ollama, custom providers
- Hybrid search (keyword + cosine similarity) on PostgreSQL
- Demo GIF in README

## [0.4.0] - 2026-02-15

### Changed

- Rebranded from stele-mcp to gnosis-mcp
- Published to PyPI
- Added configurable tuning knobs via env vars

## [0.3.0] - 2026-02-14

### Added

- Structured logging
- get_doc max_length parameter
- Safer frontmatter parsing

## [0.2.0] - 2026-02-13

### Added

- Resources (gnosis://docs, gnosis://categories)
- Write tools (upsert, delete, update_metadata)
- Multi-table support (PostgreSQL)
- Webhook notifications

## [0.1.0] - 2026-02-12

### Added

- Initial release: PostgreSQL backend, search_docs tool, ingest command
