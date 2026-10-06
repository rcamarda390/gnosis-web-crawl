---
title: "Releases & CI/CD: Release Workflow"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/releases.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Releases & CI/CD: Release Workflow."
relates_to: ["headroom-docs-content-docs-releases", "headroom-docs-content-docs-releases-3"]
---

# Releases & CI/CD

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/releases.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Releases & CI/CD: Release Workflow.

## Release Workflow

The `release.yml` workflow runs when a GitHub Release is published, which normally happens when the release-please PR is merged. It also supports manual `workflow_dispatch` and PR dry-runs for release-critical workflow/package changes.

```
detect-version → build → build-wheels ─┬→ collect-dist ─┐
                       │               └→ smoke-import-wheels ─┬→ publish-pypi ─┐
                       ├──────────────────────────────────────┼→ publish-docker ┤
                       ├→ publish-npm ──────────────────────────────────────────┤
                       └→ publish-github-packages ──────────────────────────────┴→ create-release
```

`build-wheels` fans out to `collect-dist` and `smoke-import-wheels` in
parallel (both only need the wheel artifacts, not each other).
`publish-npm` and `publish-github-packages` only need `detect-version` +
`build` -- they do not wait on the wheel matrix at all. `publish-pypi` and
`publish-docker` both gate on `smoke-import-wheels`. `create-release` is the
only job that waits on everything (`.github/workflows/release.yml:78-1004`).

The workflow never commits back to the repo.

## detect-version

Resolves the release version from the trigger. On `release: published`, it uses the published tag (`vX.Y.Z`) as the manual version for the run. On `workflow_dispatch`, it uses the optional `version` input when provided. PR dry-runs compute a version without publishing.

## build

1. Syncs version across package files via `scripts/version-sync.py --version {npm_version}`
2. Verifies package versions with `scripts/verify-versions.py`
3. Generates the changelog artifact
4. Builds npm release packages for the TypeScript SDK and OpenClaw plugin
5. Uploads release asset artifacts for downstream publish jobs

## build-wheels

Builds the Python wheel matrix for Linux x86_64, Linux arm64, Apple Silicon macOS, Intel macOS, and Windows x86_64, plus one source distribution (`.github/workflows/release.yml:214-264`). Linux wheels are audited for glibc symbol compatibility.

## collect-dist

Collects the wheel matrix, source distribution, and npm tarballs into the canonical artifacts used by publishing and GitHub Release asset upload.

## smoke-import-wheels

Installs the built wheels into representative customer environments and imports `headroom._core`. This blocks publishing if a wheel builds successfully but cannot import on its promised platform floor.

## publish-pypi

Downloads the Python dist artifact and publishes to PyPI via `pypa/gh-action-pypi-publish@v1.13.0` (trusted publisher).

## publish-npm

Publishes all npm packages to npmjs.org:
- `sdk/typescript/` as `headroom-ai`
- `plugins/openclaw/` as `headroom-openclaw`
- `plugins/opencode/` as `headroom-opencode`

## publish-github-packages

Publishes both Node packages to GitHub Package Registry (`npm.pkg.github.com`) using the current repository owner as the npm scope:
- `sdk/typescript/` as `@{owner}/headroom-ai`
- `plugins/openclaw/` as `@{owner}/headroom-openclaw`

## GitHub release assets

Uploads the built Python distributions and both npm tarballs to the GitHub Release created in the current repository. GitHub Packages does not provide a PyPI-compatible package registry, so the workflow publishes Python wheels and sdists to GitHub as release assets while npm packages go to GitHub Package Registry and Docker images go to GHCR.

## publish-docker

Calls the reusable Docker workflow to publish GHCR images with the same semantic version and synced package metadata as the rest of the release.

## create-release

Creates or updates the GitHub Release in the current repo and uploads the built Python distributions and npm tarballs as release assets. PyPI publish is a hard gate unless `PYPI_SKIP=true`, so release notes and assets do not advertise a version that failed to publish to PyPI.
