---
title: "CI/CD Flow Diagrams: Release Flow"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/ci-cd-flows.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use CI/CD Flow Diagrams: Release Flow."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-ci-cd-flows.md
  - by-subject/headroom/docs/headroom-docs-content-docs-ci-cd-flows-3.md
---

# CI/CD Flow Diagrams

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/ci-cd-flows.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use CI/CD Flow Diagrams: Release Flow.

## Release Flow

```mermaid
flowchart TD
    A[Merge ordinary PR to main] --> B[Release Please on push to main]
    B --> C{Commit is releasable?}
    C -- docs, ci, chore only --> D[No release PR change]
    C -- fix, feat, breaking change --> E[Create or update Release PR]
    E --> F[Release PR contains version bump and changelog]
    F --> G{Ready to ship?}
    G -- no --> H[Keep merging regular PRs; bot updates Release PR]
    G -- yes --> I[Merge Release PR]
    I --> J[release-please tags vX.Y.Z and publishes GitHub Release]
    J --> K[release.yml starts on release: published]
    K --> L[detect-version]
    L --> M[build: sync versions, verify versions, changelog, npm packs]
    M --> N[build-wheels matrix]
    N --> O[collect-dist]
    N --> P[smoke-import wheels]
    O --> Q{Smoke import green?}
    P --> Q
    Q -- no --> R[Stop before publishing broken wheels]
    Q -- yes --> S[publish PyPI]
    M --> T[publish npm packages]
    M --> U[publish GitHub Package Registry packages]
    P --> V[publish Docker images through docker.yml]
    S --> W{PyPI published or PYPI_SKIP=true?}
    W -- no --> X[Do not update release assets]
    W -- yes --> Y[Create or update GitHub Release assets and notes]
    T --> Y
    U --> Y
    V --> Y
```

## Release Decision Tree

```mermaid
flowchart TD
    A[Need a release?] --> B{Release PR exists?}
    B -- no --> C[Merge at least one releasable conventional commit to main]
    B -- yes --> D{Release PR checks green and changelog correct?}
    D -- no --> E[Fix source PRs or release config, then let release-please update]
    D -- yes --> F{Registry skip variables needed?}
    F -- yes --> G[Set PYPI_SKIP, NPM_SKIP, or GH_PACKAGES_SKIP deliberately]
    F -- no --> H[Merge Release PR]
    G --> H
    H --> I[Watch release.yml]
    I --> J{Failure before publish?}
    J -- yes --> K[Fix and rerun before any package is public]
    J -- no --> L{Failure after partial publish?}
    L -- yes --> M[Use rerun or skip variables to reach consistent GitHub Release state]
    L -- no --> N[Release complete]
```

## Docker Publish Flow

docker.yml can run directly on push, workflow_dispatch, or release: published, and it is also called by release.yml.

```mermaid
flowchart TD
    A[Docker workflow starts] --> B[Matrix: variant x architecture]
    B --> C[Build each platform image by digest only]
    C --> D[Smoke-test image imports pydantic_core and headroom._core]
    D --> E{Smoke test green?}
    E -- no --> F[Stop before tag manifest]
    E -- yes --> G[Upload digest marker]
    G --> H[Per-variant manifest merge]
    H --> I[Apply tags to multi-arch manifest]
    I --> J{Release event?}
    J -- yes --> K[Version tags and latest retag rules]
    J -- no --> L[Branch, PR, dev, or manual tags as configured]
```

## Docs Validate + Deploy Flow

.github/workflows/docs.yml ("Validate Docs") only validates -- it has no
deploy step. Deployment of the Next.js/Fumadocs site at
docs.headroomlabs.ai is owned entirely by Vercel's own Git integration,
outside GitHub Actions (.github/workflows/docs.yml:1-9).

```mermaid
flowchart TD
    A[Docs change in PR] --> B{docs/** or docs.yml changed?}
    B -- no --> C[Validate Docs workflow does not run]
    B -- yes --> D[Validate Docs workflow: npm ci and npm run build]
    D --> E{Build green?}
    E -- no --> F[Fix before merge]
    E -- yes --> G[PR review and normal checks]
    G --> H[Merge to main]
    H --> I[Vercel Git integration builds and deploys, independent of GitHub Actions]
```

## Manual Validation Flow

Use this when editing workflows or release automation.

```mermaid
flowchart TD
    A[Edit workflow or release scripts] --> B[Run local workflow validation]
    B --> C[actionlint]
    B --> D[act dry-run fixtures]
    C --> E{Local validation green?}
    D --> E
    E -- no --> F[Fix before opening or updating PR]
    E -- yes --> G[Push PR]
    G --> H[workflow-validation job reruns same validation in CI]
```

Recommended local command:

```bash
bash scripts/validate-workflows.sh
```

For release dry-runs:

```bash
act workflow_dispatch -W .github/workflows/release.yml -e .github/act/dry-run.json
```
