---
title: "CodeBurn Architecture: Tests"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/architecture.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn Architecture: Tests."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-architecture.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-architecture-6.md
---

# CodeBurn Architecture

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/architecture.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn Architecture: Tests.

## Tests

npm test runs vitest, scoped to tests/. 266 test files live there:

- tests/ root (209 files) covers CLI, parser, optimize, cache, format, models, plans.
- tests/security/ (1 file) covers prototype-pollution guards.
- tests/providers/ (49 files) covers per-provider parsing.
- tests/sharing/ (7 files) covers the share/export surface.
- tests/setup/ holds the env-isolation setup file, not specs.
- tests/fixtures/ holds redacted real-world session data.

The scope is deliberate: the Electron app under app/ has its own vitest config and its
own jsdom dependency, so vitest's default glob must not reach it from a root install.
The four cache-refresh-lock suites are excluded from npm test and run serially via
npm run test:locks, because they exercise a cross-process file lock and fail under full
worker pressure.

Three providers ship without dedicated test files today: claude, goose, qwen. Closing this gap is a standing good-first-issue.

CI runs Semgrep against .semgrep/rules/no-bracket-assign-hot-paths.yml over src/providers/ and src/parser.ts (.github/workflows/ci.yml). The vitest suite runs in CI too, via .github/workflows/tests.yml, on every pull request and every push to main.
