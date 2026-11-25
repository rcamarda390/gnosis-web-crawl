---
title: "Releases & CI/CD: Configuration"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/releases.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Releases & CI/CD: Configuration."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-releases.md
  - by-subject/headroom/docs/headroom-docs-content-docs-releases-2.md
  - by-subject/headroom/docs/headroom-docs-content-docs-releases-4.md
---

# Releases & CI/CD

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/releases.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use Releases & CI/CD: Configuration.

## Configuration

All package names, registry URLs, and environment names are defined as top-level env constants:

```yaml
env:
  PYPI_PACKAGE: headroom-ai
  PYPI_ENVIRONMENT: pypi
  NPM_REGISTRY_URL: https://registry.npmjs.org
  NPM_SDK_PACKAGE: headroom-ai
  NPM_OPENCLAW_PACKAGE: headroom-openclaw
  NPM_OPENCODE_PACKAGE: headroom-opencode
  GITHUB_PACKAGES_REGISTRY_URL: https://npm.pkg.github.com
```

To rename a package, update the corresponding constant — all references throughout the workflow update automatically.

## Safety Gates

Each publish job requires all of the following to be true (.github/workflows/release.yml:768, PyPI shown; npm/GitHub Packages mirror it with their own skip variable):

```yaml
if: github.event_name != 'pull_request' && github.event.inputs.dry_run != 'true' && vars.PYPI_SKIP != 'true'
```

To skip a publish target, set the corresponding GitHub Actions variable:

| Variable | Effect |
|----------|--------|
| PYPI_SKIP=true | Skip PyPI publish |
| NPM_SKIP=true | Skip both npm publishes |
| GH_PACKAGES_SKIP=true | Skip GitHub Package Registry publish |

Set these in: GitHub repo → Settings → Variables → Actions Variables → New repository variable.

PyPI publishing is a hard gate for GitHub Releases unless PYPI_SKIP=true.
If the PyPI upload fails, the workflow stops before creating or updating the
GitHub Release, so release notes cannot advertise a version that was not
published to PyPI.

Before release artifacts are built, the workflow runs:

```bash
python scripts/verify-versions.py
```

That gate fails on cross-package version drift. The sdist build is also checked
for a top-level LICENSE file before any publish job can consume it.

## Workflow Triggers

Release Please runs on pushes to main and maintains the release PR:

```yaml
on:
  push:
    branches: [main]
```

The publish workflow runs when a GitHub Release is published, on PR dry-runs for release-critical paths, and by manual dispatch:

```yaml
on:
  release:
    types: [published]
  pull_request:
    paths:
      - ".github/workflows/release.yml"
      - ".github/workflows/docker.yml"
      - "crates/headroom-py/**"
      - "pyproject.toml"
      - "scripts/verify-versions.py"
      - "scripts/version-sync.py"
      - "Cargo.toml"
      - "Cargo.lock"
  workflow_dispatch:
    inputs:
      version:
        description: "Manual version override"
        required: false
      dry_run:
        description: "Skip publish"
        type: boolean
        default: false
```
- Normal release: merge the release-please PR; the bot publishes a GitHub Release, which triggers release.yml.
- PR dry-run: release-critical PRs build and smoke-import wheels before merge, but do not publish.
- Manual dispatch: use version to override the release version and dry_run: true to skip publish steps.

## Local Testing with act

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

This runs the full workflow end-to-end with dry_run=true, skipping all publish steps.

### Simulate Release Please

```bash
act push -W .github/workflows/release-please.yml -e .github/act/push-feat.json
```

The push-feat.json event file simulates a feat: commit on main so the release-please workflow can be validated locally.

### Simulate a Published Release

```bash
act release -W .github/workflows/release.yml -e .github/act/release-published.json -n
```

The release-published.json event file simulates the event emitted when the release-please PR is merged.

### Validate the Release and Docker Workflows

```bash
bash scripts/validate-workflows.sh
```

This runs actionlint plus act -n against the release and Docker workflows using the checked-in .github/act/*.json event fixtures. CI runs the same script in the workflow-validation job so branch changes to release automation are validated before merge.

### Local Secrets

```bash
cp .env.act.example .env.act
# Edit .env.act and add your test tokens
```

act automatically reads .env and passes values as workflow secrets.
