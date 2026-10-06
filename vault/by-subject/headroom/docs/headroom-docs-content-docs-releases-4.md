---
title: "Releases & CI/CD: Local Testing with `act`"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/releases.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Releases & CI/CD: Local Testing with `act`."
relates_to: ["headroom-docs-content-docs-releases", "headroom-docs-content-docs-releases-3"]
---

# Releases & CI/CD

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/releases.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Releases & CI/CD: Local Testing with `act`.

## Local Testing with `act`

### Prerequisites

```bash
# macOS
brew install act actionlint

# Windows
winget install act
winget install actionlint
```

### Dry-run Test

```bash
act workflow_dispatch -W .github/workflows/release.yml -e .github/act/dry-run.json
```

This runs the full workflow end-to-end with `dry_run=true`, skipping all publish steps.

### Simulate Release Please

```bash
act push -W .github/workflows/release-please.yml -e .github/act/push-feat.json
```

The `push-feat.json` event file simulates a `feat:` commit on `main` so the release-please workflow can be validated locally.

### Simulate a Published Release

```bash
act release -W .github/workflows/release.yml -e .github/act/release-published.json -n
```

The `release-published.json` event file simulates the event emitted when the release-please PR is merged.

### Validate the Release and Docker Workflows

```bash
bash scripts/validate-workflows.sh
```

This runs `actionlint` plus `act -n` against the release and Docker workflows using the checked-in `.github/act/*.json` event fixtures. CI runs the same script in the `workflow-validation` job so branch changes to release automation are validated before merge.

### Local Secrets

```bash
cp .env.act.example .env.act
# Edit .env.act and add your test tokens
```

`act` automatically reads `.env` and passes values as workflow secrets.

## Workflow Files Reference

| File | Purpose |
|------|---------|
| `.github/workflows/release.yml` | Main release pipeline |
| `.github/workflows/release-please.yml` | Release PR aggregation from conventional commits |
| `.github/workflows/ci.yml` | CI — lint, test, commitlint |
| `.github/workflows/publish.yml` | Manual-only PyPI fallback (superseded by `release.yml`) |
| `.commitlintrc.json` | Conventional commit rules |
| `scripts/version-sync.py` | Sync version across all packages |
| `scripts/changelog-gen.py` | Generate changelog from git log |
| `scripts/verify-versions.py` | Pre-release version alignment check |
| `.github/act/dry-run.json` | `act` event file for dry-run testing |
| `.github/act/push-feat.json` | `act` event file for feat commit testing |
| `.github/act/release-published.json` | `act` event file for release publish simulation |
| `.github/act/docker-version.json` | `act` event file for Docker workflow validation |
| `scripts/validate-workflows.sh` | Shared `actionlint` + `act -n` workflow validation script |
| `.actrc` | Default `act` flags (Ubuntu runner, reuse, quiet) |
| `.actrc.local.example` | Local `act` override template |

## Required GitHub Secrets

| Secret | Purpose | Where to Get |
|--------|---------|--------------|
| `NPM_TOKEN` | Publishing to npmjs.org | npmjs.com → Account → Access Tokens |
| `GITHUB_TOKEN` | GitHub Package Registry (auto-provided) | Automatically available in GitHub Actions |

The PyPI publish uses trusted publisher OIDC — no secret required, only the `pypi` GitHub Environment must be configured with your PyPI project.

## Release Cadence

Day to day:

1. Merge regular PRs to `main`.
2. Release Please updates the open release PR when releasable conventional commits land.
3. Review the release PR changelog and version bump.
4. Merge the release PR when ready to ship.
5. Watch `release.yml` publish PyPI, npm, GitHub Packages, Docker, and GitHub Release assets.
