---
title: "CI/CD Flow Diagrams: Gate Summary"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/ci-cd-flows.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use CI/CD Flow Diagrams: Gate Summary."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-ci-cd-flows.md
  - by-subject/headroom/docs/headroom-docs-content-docs-ci-cd-flows-2.md
---

# CI/CD Flow Diagrams

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/ci-cd-flows.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use CI/CD Flow Diagrams: Gate Summary.

## Gate Summary

| Flow | Trigger | Main gates | Success condition |
|------|---------|------------|-------------------|
| PR governance | pull_request_target, schedule, manual | Template, readiness labels, merge state, check labels | PR has no governance blockers |
| CI | PR, push to main, manual | Path filter, lint, mypy, wheel build, model prefetch, test shards, package smoke | Required jobs green or path-skipped |
| Rust | Rust paths, schedule | fmt, clippy, cargo test, wheel build, audit | Rust checks green; nightly parity is allowed to fail in Phase 0 |
| E2E | CLI, install, wrap, Docker, package paths | Docker init/wrap, native init/wrap/install, platform smoke | Relevant lifecycle checks green |
| Release dry-run | PRs touching release-critical paths | Version detection, wheel matrix, smoke imports | Publish path can build before merge |
| Release publish | GitHub Release published by release-please | Version sync, changelog, wheels, smoke import, PyPI gate, npm, GPR, Docker | Public packages and GitHub Release assets are consistent |
| Docs validate | PR touching docs/**, manual | Next.js/Fumadocs build | Build succeeds; deploy itself is done by Vercel's Git integration, not this workflow |

## Workflow Ownership

| Workflow | Owns |
|----------|------|
| .github/workflows/pr-health.yml | PR body governance, readiness labels, rebase/conflict/failing-check labels |
| .github/workflows/ci.yml | Python lint, type checks, wheel build, test shards, package smoke, workflow validation |
| .github/workflows/rust.yml | Rust workspace quality gates and native wheel smoke artifacts |
| .github/workflows/init-e2e.yml | Dockerized headroom init behavior |
| .github/workflows/wrap-e2e.yml | Dockerized headroom wrap behavior |
| .github/workflows/init-native-e2e.yml | Host-specific headroom init -g smoke tests |
| .github/workflows/install-native-e2e.yml | Host-specific install CLI smoke tests |
| .github/workflows/wrap-native-e2e.yml | Host-specific wrap prepare-only smoke tests |
| .github/workflows/devcontainers.yml | Devcontainer startup and linked worktree compatibility |
| .github/workflows/release-please.yml | Release PR aggregation from conventional commits |
| .github/workflows/release.yml | Release build, wheel smoke-import gates, registry publishing, GitHub Release assets |
| .github/workflows/docker.yml | GHCR multi-architecture image builds and manifests |
| .github/workflows/docs.yml | Validates the Next.js/Fumadocs build on docs PRs; deploys nothing -- Vercel's own Git integration owns the actual deploy |
