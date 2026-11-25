---
title: "Changelog: Fixed"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: Fixed."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-11.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-13.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed.

## Fixed

- documentation_chunks_vec vectors no longer leak on re-ingest (sqlite_schema.py + sqlite_backend.py). The FTS shadow table had INSERT/DELETE/UPDATE triggers keeping it in lockstep; the vec0 virtual table had none. Every upsert_doc path (plus delete_doc and the git-history re-ingest) does a DELETE FROM documentation_chunks WHERE file_path = ? followed by fresh INSERTs — old vec0 rows were left behind as orphans pointing to gone chunk IDs. Over months of dogfooding, a dev laptop DB had 4528 vectors vs 4267 chunks (261 orphan leak). New chunks_ad_vec trigger mirrors the FTS pattern: AFTER DELETE ON documentation_chunks → DELETE FROM documentation_chunks_vec WHERE chunk_id = OLD.id. get_vec0_schema() now returns a list; regression test covers the full upsert-delete-upsert cycle and asserts post-condition count parity. Existing DBs carry their historical orphans until they're re-initialized — there's no automatic migration because the count bug is cosmetic (orphan rows never get returned by KNN since their chunk_ids don't join back to anything in documentation_chunks).
- gnosis-mcp diff <path> no longer reports crawled URLs and git-history pseudo-paths as "deleted from disk" (ingest.py). diff_path scanned the filesystem under <path> and pulled _all_ stored file paths from the DB, then marked anything not found on disk as deleted — but crawled URLs (https://…) and git-history docs (git-history/…) live only in the DB by design. A laptop with ~700 crawled URLs ran diff README.md and saw every URL listed as [-] deleted. prune had already addressed this via --include-crawled; diff now filters the same pseudo-paths unconditionally. Regression test seeds a URL and a git-history row alongside a real file and asserts the deleted bucket stays empty.

## Fixed (cont. 1)

- /health distinguishes docs from chunks (rest.py + sqlite_backend.py + pg_backend.py). Previously the endpoint labeled the post-chunking row count under the "docs" key — on a 700-doc corpus with typical chunking this read as ~4000 docs, throwing off load balancers' expected-range checks and confusing anyone reconciling /health against gnosis-mcp stats. Both backends' check_health() now also return docs_count (distinct file_path count); the REST response carries both "docs" (distinct) and "chunks" (rows).

## Security

## Removed

- llms.txt.tmpl + llms-full.txt.tmpl + scripts/render-llms.py and the corresponding render-llms.py --check CI step. Over-engineered for 4 trivial tokens; bump-version.sh now does in-place sed on llms.txt + llms-full.txt. Measured numbers (test count, MCP latency ms) stay maintainer-edited when benchmarks are re-run. One file per concept instead of two. Rationale: the template/rendered pair was added in v0.11.0 assuming more tokens would accumulate; they didn't, so it's just extra surface.
- .mcpregistry_github_token + .mcpregistry_registry_token — stale on-disk tokens from before v0.10.13's security hardening, which moved registry auth to GitHub Secrets. Files were gitignored but still on disk, confusing for anyone finding them. .gitignore entry dropped too (no longer needed).

## Changed

- .gitignore narrowed from .claude/ to .claude/agent-memory/. Only per-session subagent notes are now ignored; a future .claude/settings.json or similar team-tooling config would be trackable without fighting the ignore. No behaviour change today (no such files exist), but removes a papercut for later.
- llms-install.md restructured to cover three install paths explicitly — Path A (Claude Code plugin marketplace, one command), Path B (manual copy-paste for cherry-picking agents/skills), Path C (MCP-server-only for any editor). Previously 202 lines of MCP-only editor snippets with zero plugin coverage; now 292 lines with the plugin path front-loaded as the recommended option. Single canonical install guide — agents/README.md and skills/README.md no longer duplicate setup boilerplate, they just link here.
- README.md Claude Code Plugin table refreshed — previously listed only 3 slash commands (/search, /status, /manage) out of the 8 we actually ship. Now covers all 8 skills plus the 5 subagents the plugin installs.
