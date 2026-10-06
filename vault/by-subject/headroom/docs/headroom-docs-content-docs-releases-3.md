---
title: "Releases & CI/CD: Configuration"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/releases.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Releases & CI/CD: Configuration."
relates_to: ["headroom-docs-content-docs-releases", "headroom-docs-content-docs-releases-2", "headroom-docs-content-docs-releases-4"]
---

# Releases & CI/CD

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/releases.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Releases & CI/CD: Configuration.

## Configuration

All package names, registry URLs, and environment names are defined as top-level `env` constants:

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

Each publish job requires all of the following to be true (`.github/workflows/release.yml:768`, PyPI shown; npm/GitHub Packages mirror it with their own skip variable):

```yaml
if: github.event_name != 'pull_request' && github.event.inputs.dry_run != 'true' && vars.PYPI_SKIP != 'true'
```

To skip a publish target, set the corresponding GitHub Actions variable:

| Variable | Effect |
|----------|--------|
| `PYPI_SKIP=true` | Skip PyPI publish |
| `NPM_SKIP=true` | Skip both npm publishes |
| `GH_PACKAGES_SKIP=true` | Skip GitHub Package Registry publish |

Set these in: **GitHub repo → Settings → Variables → Actions Variables → New repository variable**.

PyPI publishing is a hard gate for GitHub Releases unless `PYPI_SKIP=true`.
If the PyPI upload fails, the workflow stops before creating or updating the
GitHub Release, so release notes cannot advertise a version that was not
published to PyPI.

Before release artifacts are built, the workflow runs:

```bash
python scripts/verify-versions.py
```

That gate fails on cross-package version drift. The sdist build is also checked
for a top-level `LICENSE` file before any publish job can consume it.

## Workflow Triggers

Release Please runs on pushes to `main` and maintains the release PR:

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
- **Normal release:** merge the release-please PR; the bot publishes a GitHub Release, which triggers `release.yml`.
- **PR dry-run:** release-critical PRs build and smoke-import wheels before merge, but do not publish.
- **Manual dispatch:** use `version` to override the release version and `dry_run: true` to skip publish steps.
