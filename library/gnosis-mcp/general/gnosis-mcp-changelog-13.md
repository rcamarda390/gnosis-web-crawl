---
title: "Changelog: Added"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: Added."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-12.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-14.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added.

## Added

- /gnosis:eval skill (skills/eval/SKILL.md) — single-shot retrieval quality check that wraps gnosis-mcp eval, interprets the numbers in plain English (Hit@5 / MRR / nDCG@10 / Precision@5), and compares to a saved baseline stored at ~/.local/share/gnosis-mcp/eval-baseline.json. Three modes: default (run + compare + recommend), quick (numbers only), save (lock current as new baseline), diff (compare without advising). Complements /gnosis:tune (which sweeps configurations); eval is the faster health-check.
- Codeberg mirror automation in .github/workflows/publish.yml — a new mirror-codeberg job pushes main + all tags to Codeberg on every tag release. Guarded so the workflow stays green when CODEBERG_TOKEN isn't set; enable by adding the secret plus optional CODEBERG_REPO / CODEBERG_USER repo variables.
- PKGBUILD ↔ .SRCINFO source-URL drift check in scripts/check-versions.sh. Catches the class of bug that slipped between v0.11.1 and v0.11.2, where the sha256-only sed fallback left .SRCINFO pointing at a content-hash PyPI path while PKGBUILD had been bumped to the predictable /source/g/ form. Normalizes $pkgver in the comparison so baseline state passes.
- .claude-plugin/plugin.json version-parity coverage. The file was 5 minor versions stale (0.6.0 while pyproject was 0.11.2) because bump-version.sh never touched it. Now bumped in lockstep and gated by check-versions.sh.

## Changed

- Workflow permissions on the repo now allow GitHub Actions to create and approve pull requests. This lets the existing pypi-resolve-and-arch-pr job finally complete its last step — opening the PR with the computed Arch sha256 — so AUR packaging stays aligned without a manual branch merge.

## Fixed

- Contact email unified to info@nicgl.com across every metadata file. Previously: pkg/arch/PKGBUILD + PKGBUILD-git had an obsolete nicholasglazer@protonmail.com, and marketplace.json had a nicholasglazer@gmail.com that didn't match the SECURITY / CODE_OF_CONDUCT / CONTRIBUTING / pyproject canonicals. Added an email field to .claude-plugin/plugin.json as well. One email everywhere now.
- sqlite:// URL prefix now stripped before opening the DB file (sqlite_backend.py). Previously GNOSIS_MCP_DATABASE_URL=sqlite:///path/docs.db (the format shown in docs/config.md, llms-install.md, and used by every tests/bench/*.py helper) was passed to aiosqlite.connect() verbatim — Linux treated the colon as a valid filename character and created a sqlite: turd-dir relative to the process cwd, with the actual DB buried inside. The server's bench_real_corpus.py runs had been quietly leaving ~/prod/gnosis-mcp/sqlite:/tmp/gnosis-real-*.db behind for months. New helper _sqlite_path_from_url() normalizes sqlite:///abs, sqlite:////abs, sqlite://:memory:, and bare paths alike; regression test asserts no sqlite: directory appears in cwd.
- Crawl now accepts text/plain and text/markdown responses (crawl.py). Previously fetch_page silently returned None for any non-text/html content-type, which bubbled up as a misleading [=] ... 304 Not Modified log line and zero chunks ingested. This excluded the entire llms-full.txt pattern used by MCP, Anthropic docs, Vercel, and other LLM-ready single-file doc bundles. Plain-text bodies now flow through as pre-extracted markdown (trafilatura skipped). The None-means-304 ambiguity in the caller is also addressed — when a URL returns None without having a cache entry, the log now reads unsupported response instead of lying about a conditional request that never happened.

## Security
