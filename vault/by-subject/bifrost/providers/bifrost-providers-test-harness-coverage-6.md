---
title: "Test Harness Coverage: Coverage report layout"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/test-harness-coverage.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Test Harness Coverage: Coverage report layout."
relates_to: ["bifrost-providers-test-harness-coverage", "bifrost-providers-test-harness-coverage-5"]
---

# Test Harness Coverage

> Source: https://docs.getbifrost.ai/providers/test-harness-coverage.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Test Harness Coverage: Coverage report layout.

## Coverage report layout

When you run the harness, `tmp/harness-failures.md` is generated with three matrices:

1. **Feature × Provider** — every feature row × every provider column
2. **Feature × Route** — same features × `drop-in` / `cross-model` / `passthrough`
3. **Per-(provider, model)** — every distinct provider/model tuple, with the exact features each one exercised

Plus three "missing coverage" lists (per-provider, per-route, per-model) that surface gaps as a backlog.

## Extending coverage

The full backlog of candidate test additions lives in [`tests/e2e/api/HARNESS_COVERAGE_BACKLOG.md`](https://github.com/maximhq/bifrost/blob/main/tests/e2e/api/HARNESS_COVERAGE_BACKLOG.md) — provider-by-provider feature inventory sourced from each provider's official docs. Adding a new test is a one-line entry in the relevant sub-folder of `provider-harness.json`.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
