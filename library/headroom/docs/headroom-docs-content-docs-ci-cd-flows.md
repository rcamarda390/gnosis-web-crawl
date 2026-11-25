---
title: "CI/CD Flow Diagrams"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/ci-cd-flows.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use CI/CD Flow Diagrams."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-ci-cd-flows-2.md
---

# CI/CD Flow Diagrams

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/ci-cd-flows.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use CI/CD Flow Diagrams.

## Purpose

This page is the quick visual map for Headroom automation. Use it when opening a PR, reviewing a PR, cutting a release, or deciding which workflow owns a failure.

The short version:

- Pull requests are gated by PR governance, path-filtered CI, targeted e2e workflows, and human review.
- Release publishing is not triggered by every merge to main. release-please maintains a release PR; merging that release PR creates the tag and GitHub Release that trigger publishing.
- Docker images are built as multi-architecture digests first, then merged into tagged manifests.
- Docs are deployed by Vercel's own Git integration, not by a GitHub Actions job -- .github/workflows/docs.yml ("Validate Docs") only builds the Next.js/Fumadocs app on pull requests touching docs/** to catch a broken build before merge; it deploys nothing.

## PR Flow

```mermaid
flowchart TD
    A[Open, edit, synchronize, or mark PR ready] --> B[PR Governance]
    B --> B1{Template complete and ready?}
    B1 -- no --> B2[Add needs author action label and governance comment]
    B1 -- yes --> B3[Add ready for review label when no blocking status exists]

    A --> C[Path filters decide workflow surface]
    C --> D{Code paths changed?}
    D -- yes --> E[CI changes job]
    E --> F[lint: ruff, format, mypy]
    E --> G[build-wheel: Rust extension wheel]
    E --> H[prefetch-model: Hugging Face cache]
    G --> I[test shards 1 to 4]
    H --> I
    G --> J[test-extras, test-agno, dashboard UI]
    E --> K[build: release-profile wheel and sdist smoke]

    C --> L{E2E paths changed?}
    L -- yes --> M[Docker native e2e and platform wrapper checks]
    C --> N{Init or wrap paths changed?}
    N -- yes --> O[Init E2E, Wrap E2E, native init or wrap smoke tests]
    C --> P{Rust paths changed?}
    P -- yes --> Q[Rust fmt, clippy, tests, wheel build, audit]
    C --> R{Devcontainer paths changed?}
    R -- yes --> S[Devcontainer validation and linked worktree smoke]
    C --> T{Release-critical paths changed?}
    T -- yes --> U[Release dry-run: wheel matrix and smoke-import gates]
    C --> V{Workflow files changed?}
    V -- yes --> W[Workflow validation with actionlint and act dry-run]

    F --> X{All required checks green?}
    I --> X
    J --> X
    K --> X
    M --> X
    O --> X
    Q --> X
    S --> X
    U --> X
    W --> X
    B3 --> X
    X -- no --> Y[Fix, rebase, or request changes]
    X -- yes --> Z[Human review and merge when approved]
```

## PR Decision Tree

```mermaid
flowchart TD
    A[Review an open PR] --> B{Draft?}
    B -- yes --> C[Do not approve. Comment with remaining readiness steps.]
    B -- no --> D{Governance label says needs author action?}
    D -- yes --> E[Fix or ask author to complete template and real behavior proof]
    D -- no --> F{Merge state dirty or behind?}
    F -- dirty --> G[Resolve conflicts before reviewing final code]
    F -- behind --> H[Rebase or update branch, then rerun checks]
    F -- clean or unknown --> I{Any failing check?}
    I -- yes --> J[Read failing logs, classify as stale-main, infra, or code bug]
    J --> K{Can maintainer safely fix without changing author intent?}
    K -- yes --> L[Patch, test locally, push with lease]
    K -- no --> M[Request changes with exact file and line references]
    I -- no --> N{Code review complete?}
    N -- no --> O[Review diff, tests, docs, and behavior proof]
    N -- yes --> P[Approve]
```

## Fork Workflow Approval

GitHub may leave product workflows in action_required for first-time or fork contributors. Approve only after the diff is safe enough to execute in CI.

```mermaid
flowchart TD
    A[Fork PR has action_required workflows] --> B{Diff is understandable and not suspicious?}
    B -- no --> C[Do not approve. Ask for changes or close if unsafe.]
    B -- yes --> D{Workflow runs use pull_request with read-scoped token?}
    D -- no --> E[Inspect workflow permissions before approving]
    D -- yes --> F[Approve queued CI runs]
    F --> G[Wait for fresh check results on latest head SHA]
```
