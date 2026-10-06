---
title: "Releases & CI/CD"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/releases.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Releases & CI/CD."
relates_to: ["headroom-docs-content-docs-releases-2"]
---

# Releases & CI/CD

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/releases.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Releases & CI/CD.

## Overview

Headroom uses `release-please` to maintain a release PR from conventional commits on `main`. Merging that release PR creates the release tag and GitHub Release, which triggers `.github/workflows/release.yml` to publish all packages, build version-matched Docker images, and attach release assets.

The release workflow also calls `.github/workflows/docker.yml` as a reusable workflow so GHCR images are published in the same release run with the exact same synced version as PyPI, npm, and GitHub release assets.

For the end-to-end visual flow, see [CI/CD Flow Diagrams](/docs/ci-cd-flows).

## Packages & Registries

| Package | Type | Registry | Environment Variable |
|---------|------|----------|----------------------|
| `headroom-ai` | Python | PyPI | `PYPI_PACKAGE` |
| `headroom-ai` | TypeScript SDK | npmjs.org | `NPM_SDK_PACKAGE` |
| `headroom-openclaw` | TypeScript plugin | npmjs.org | `NPM_OPENCLAW_PACKAGE` |
| `headroom-opencode` | TypeScript plugin | npmjs.org | `NPM_OPENCODE_PACKAGE` |
| `@{owner}/headroom-ai` | TypeScript SDK | GitHub Package Registry | — |
| `@{owner}/headroom-openclaw` | TypeScript plugin | GitHub Package Registry | — |
| `headroom-ai-{version}.tar.gz` / `headroom_ai-{version}-py3-none-any.whl` | Python package distributions | GitHub Release (`{owner}/headroom`) | — |
| `headroom-ai-{version}.tgz` / `headroom-openclaw-{version}.tgz` | Node release assets | GitHub Release (`{owner}/headroom`) | — |
| `ghcr.io/{owner}/headroom` | Docker image | GitHub Container Registry | — |

## Version Strategy

Release Please calculates the release version from conventional commits and the release manifest. The release workflow still computes and verifies the version it is about to publish:

1. `.release-please-config.json` defines release-please behavior.
2. `.release-please-manifest.json` tracks current package versions.
3. The release PR updates versions and changelog content.
4. Merging the release PR publishes a GitHub Release tagged `vX.Y.Z`.
5. `release.yml` uses that tag as the manual version for the publish run.

### Version Files

- `.release-please-config.json` - release-please package configuration
- `.release-please-manifest.json` - release-please version manifest
- `pyproject.toml` - `[project].version`
- `headroom/_version.py` - `__version__`, synced at build time
- `plugins/openclaw/package.json` - `version`, synced at build time
- `plugins/opencode/package.json` - `version`, synced at build time
- `sdk/typescript/package.json` - `version`, synced at build time

`release.yml` does not commit back to the repo. Version synchronization happens inside the release build workspace.

## Conventional Commits & Semantic Bumping

Release Please analyzes unreleased conventional commits and applies the highest required bump level:

| Commit | Bump |
|--------|------|
| `fix:` | patch |
| `feat:` | minor |
| Any conventional commit with `!` or any commit with `BREAKING CHANGE` in the body | major |
| `docs:`, `ci:`, `chore:`, `refactor:` | no release note by default unless configured |

Commits are linted in CI via `commitlint` using `@commitlint/config-conventional`.

The release PR is the place where version and changelog changes are reviewed before publishing.
