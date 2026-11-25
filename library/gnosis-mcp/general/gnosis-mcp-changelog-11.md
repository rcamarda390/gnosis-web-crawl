---
title: "Changelog: [0.11.6] - 2026-04-19"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: [0.11.6] - 2026-04-19."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-10.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-12.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: [0.11.6] - 2026-04-19.

## [0.11.6] - 2026-04-19

### Added

### Changed

### Fixed

- Local embed provider no longer inherits the OpenAI default model (config.py). GNOSIS_MCP_EMBED_PROVIDER=local with no EMBED_MODEL used to leave embed_model="text-embedding-3-small" (the OpenAI default), then pass that into LocalEmbedder, which tried to GET https://huggingface.co/text-embedding-3-small/… and 401'd. This was the exact failure every first-time user hit after wiring gnosis-mcp into Claude Code. __post_init__ now swaps in MongoDB/mdbr-leaf-ir when provider is local and the user didn't pick a model. Explicit EMBED_MODEL values are preserved; non-local providers keep their own defaults.
- Auto-embed failure in search_docs + /api/search no longer crashes the request (server.py + rest.py). A HuggingFace 401 / network blip / wrong model id used to propagate out of the tool as an unhandled exception, so the whole search failed instead of returning FTS5 results. Both callsites now catch Exception, log a warning, and fall back to keyword-only — hybrid degrades instead of breaking.
- MCP semantic-search env documentation (llms-install.md). The "Optional: Add Semantic Search" section used to cover CLI usage (gnosis-mcp search --embed) but didn't mention that MCP clients calling search_docs need GNOSIS_MCP_EMBED_PROVIDER=local in the server's env block. Added the missing JSON snippet and a note about GNOSIS_MCP_EMBED_MODEL override + graceful-fallback behaviour.

### Security

## [0.11.5] - 2026-04-19

### Added

### Changed

### Fixed

- Binary files with a text extension no longer ingest as garbled markdown (ingest.py). A PNG mistakenly saved as image.txt used to pass the UTF-8-replace pathway, storing # Image\n\n�PNG\n^Z… as searchable content and polluting both FTS5 and dense indexes with junk tokens. New _looks_binary() helper samples the first 2KB and skips anything containing NUL bytes — the strongest unambiguous not-text signal.
- Empty Jupyter notebooks no longer index their raw JSON wrapper (ingest.py). _convert_ipynb fell back to return text when cells == [], meaning {"cells": [], "metadata": {}, "nbformat": 4, ...} got stored as the document's content. Now returns "" so the new post-convert size guard skips it cleanly.
- Post-convert size guard applied to every format, not just PDF (ingest.py). The pre-convert 50-char threshold caught tiny raw files but let converters with vacuous output (empty ipynb, CSVs with only a header row) through to write a single empty chunk. Added the same if len(md_text.strip()) < 50: skip clause for plain-text / JSON / TOML / CSV / ipynb, mirroring PDF's existing path.
- tags: [alpha, beta] frontmatter now parses as ["alpha", "beta"] instead of ["[alpha", "beta]"] (ingest.py). parse_frontmatter treats every value as a string and the downstream code did a naive split(","), so YAML inline-list syntax leaked the literal [ and ] characters into the stored tags. New _parse_tags_value() strips enclosing brackets before splitting and also strips surrounding quotes on each entry; tests cover inline-list, comma-separated, quoted, and blank-dropping cases.

### Security

## Added

## Changed
