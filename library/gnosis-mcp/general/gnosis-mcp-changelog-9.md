---
title: "Changelog: [0.13.2] - 2026-04-19"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: [0.13.2] - 2026-04-19."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-8.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-10.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: [0.13.2] - 2026-04-19.

## [0.13.2] - 2026-04-19

### Changed

- README reshape — Performance section now sits right after Features (was near the bottom of a 700-line file) so the numbers that matter to a new reader hit within the first three screenfuls. Added a ## Performance → Tokens saved paragraph with a live gnosis-mcp savings sample output — evidence for the token-savings claim the landing page makes, now matching in the primary doc.
- Configuration table compressed to 5 rows — the full ~40-variable list moved behind a link to docs/config.md and the site equivalent at gnosismcp.com/doc/docs/config. Casual readers see the decisions they actually need to make on day one; power users follow one link for the rest.
- Transport section cut from 32 lines to 13 — stdio vs HTTP tradeoff stays explicit, the full rationale + systemd/Docker notes moved to gnosismcp.com/doc/docs/deployment.
- REST API section cut to the endpoint table — env vars and curl examples moved to docs/rest-api.md / gnosismcp.com/doc/docs/rest-api. The endpoint table stays because it's the thing someone scanning for "can I hit this from a web app" needs at a glance.

### Fixed

- No code changes; README-only. PyPI re-renders on any README change so the patch bump is required per project policy.

### Security

## [0.13.1] - 2026-04-19

### Fixed

- gnosis-mcp savings no longer raises OperationalError: no such column: tokens_returned on databases created before v0.12 (sqlite_backend.py). The v0.12.0 schema migration was tied to init_schema() — called during gnosis-mcp init-db, not during normal startup() — so any existing user who skipped init-db after upgrading hit a hard crash when running the savings CLI. Migration now runs from startup() via _ensure_post_v0_12_columns() (idempotent ALTER TABLE per missing column), and savings_report() itself feature-detects the columns and returns all-zeros rather than raising when an unusual schema is encountered. Regression test builds a v0.11.x-shaped table directly, brings up the backend, and asserts the report method doesn't crash.
- tests/bench/sweep_new_knobs.py — dev-time 4-config sweep script added for anyone investigating the effect of COLLAPSE_BY_DOC × MMR_LAMBDA on their own corpus. Runs the same 30 goldens through the full server-side pipeline (backend.search → MMR → collapse-by-doc → truncate) so post-processor effects actually show up. First published numbers on the laptop dev-docs corpus: collapse-by-doc +2.2 nDCG points, MMR λ=0.6 −24 nDCG points + 48× latency (because candidate content re-embedding). MMR is opt-in and the knob works; the bench just doesn't test the use case MMR is designed for (diverse multi-intent queries rather than single-target lookups).

### Security

## [0.13.0] - 2026-04-19

### Added

- GNOSIS_MCP_MMR_LAMBDA — opt-in Maximal Marginal Relevance (Carbonell & Goldstein 1998) re-ranking for search_docs. Default 1.0 = pure relevance (current behaviour, exact identity). Any value in (0.0, 1.0) enables greedy diversity-aware reordering: at each step the candidate maximising λ · cos(q, d) − (1 − λ) · max_{d' ∈ S} cos(d, d') wins, where S is the already-picked set. λ=0.6 is the community default for dev-docs where moderate diversity helps without abandoning relevance. Runs on the top-K candidates after rerank (if enabled) and before collapse_by_doc. Embeds candidate content on-the-fly via the existing local embedder — no new dependency, no backend API change. Fail-soft: any exception in the embedding path logs a warning and returns the original order, so misconfiguration degrades instead of breaking search_docs.
- fetch_limit auto-bumps to limit × 5 when MMR is active, mirroring the collapse-by-doc headroom pattern — MMR only diversifies what it's given, so a bigger candidate pool produces a better top-K. No overlap cost when both features are on; the fetch bumps compose via max.

### Security
