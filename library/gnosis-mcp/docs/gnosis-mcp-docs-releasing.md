---
title: "Releasing gnosis-mcp"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/releasing.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Releasing gnosis-mcp."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-releasing-2.md
---

# Releasing gnosis-mcp

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/releasing.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Releasing gnosis-mcp.

The full, auditable pipeline for shipping a new version. Every command
below is scripted — no manual version edits anywhere.

## TL;DR

```bash
# 1. Bump + tag + commit (library repo)
scripts/release.sh 0.11.0

# 2. Push — this triggers PyPI + GHCR + MCP Registry automatically
git push github main --tags
git push codeberg main --tags
git push selify main --tags     # non-critical mirror

# 3. Update website (separate repo)
cd /home/ng/prod/gnosismcp.com
scripts/bump-version.sh 0.11.0
pnpm graph-data && pnpm build
wrangler pages deploy .svelte-kit/cloudflare --project-name gnosismcp-com

# 4. Confirm
# Watch the four downstream registries resolve (see §6 below)
```

Everything under §1–§8 is automated by those commands. If you need to
deviate, the detail is below.

## 0. Release cadence + versioning

- Patch (x.y.Z): bugfixes, docs, no new required deps, no tool/resource
  API changes. Default cadence — any time a fix lands on main.
- Minor (x.Y.0): new features, new optional deps, additive tool/resource
  surface. Default for quarterly/feature releases.
- Major (X.0.0): breaking change to the tool/resource API, DB schema,
  or required deps. Plan + 2-week notice in CHANGELOG.

SemVer applies to the user-facing surface: MCP tools, resources,
CLI flags, env vars, REST endpoints. Internal refactors do not trigger
a bump on their own.

## 1. Pre-release checklist

Before running scripts/release.sh, confirm:

- [ ] All PRs for this release are merged to main
- [ ] main is green on CI (gh run list --branch main --limit 5)
- [ ] Benchmarks re-run if retrieval-path code changed
  (uv run python tests/bench/bench_beir.py --dataset scifact — sanity)
- [ ] docs/bench-experiments-*.md updated if new results were measured
- [ ] CHANGELOG [Unreleased] section is populated with the actual
  user-visible changes (Added / Changed / Fixed / Security)
- [ ] docs/ entries for any new features exist (not just code docstrings)
- [ ] agents/ and skills/ updated if the tool surface changed

## 2. Cut the release (one command)

```bash
scripts/release.sh 0.11.0
```

This runs scripts/bump-version.sh under the hood and then:

1. Verifies clean tree + on main + tag doesn't already exist
2. Edits every authoritative version string (see §3)
3. Rolls CHANGELOG.md — [Unreleased] becomes [0.11.0] — 2026-04-18
   with a fresh empty [Unreleased] above it
4. Runs the test suite (pytest -x)
5. Runs scripts/check-versions.sh for parity
6. Shows you the diff; asks for y/N confirmation
7. Creates release: v0.11.0 commit + annotated v0.11.0 tag

Nothing pushed yet.

## 3. What the bump script touches

Authoritative code + config (must all match):

| File | Field |
|---|---|
| pyproject.toml | version = "..." |
| src/gnosis_mcp/__init__.py | __version__ = "..." |
| server.json | top-level .version and .packages[0].version |
| marketplace.json | .plugins[0].version |

Docs that move on version:

| File | What changes |
|---|---|
| CHANGELOG.md | [Unreleased] section rolls to [X.Y.Z] — YYYY-MM-DD |
| SECURITY.md | "latest X.Y.x patch receives security fixes" updated |
| uv.lock | regenerated via uv sync |

Intentionally not auto-bumped:

- docs/benchmarks.md, docs/bench-experiments-*.md — "captured on
  v0.10.13" is a historical measurement, not a live reference. Update
  manually if you re-ran benchmarks.
- docs/rest-api.md — version: "0.10.13" appears in an example JSON
  response; update manually if the example is out of date.
- llms.txt, llms-full.txt body text — may reference prior versions
  for context. Script flags but doesn't edit.

## 4. Push

Per the three-remote policy (see CLAUDE.md § git-safety):

```bash
git push github main --tags       # triggers Actions → PyPI + GHCR + MCP Registry
git push codeberg main --tags
git push selify main --tags        # may fail if ssh absent — non-critical
```
