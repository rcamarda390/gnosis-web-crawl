---
title: "Contributing to CodeBurn: Tests"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CONTRIBUTING.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Contributing to CodeBurn: Tests."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-contributing.md
  - by-subject/codeburn-repo/general/codeburn-repo-contributing-3.md
---

# Contributing to CodeBurn

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CONTRIBUTING.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Contributing to CodeBurn: Tests.

## Tests

- Each new provider should ship with a fixture-based test under tests/providers/. The three providers without test files today (claude, goose, qwen) are a known gap; new code should not add to that list.
- Each new optimize detector in src/optimize.ts needs at least one positive and one negative case in tests/optimize.test.ts.
- If your change affects the menubar JSON contract, update tests/menubar-json.test.ts.
- A new test that exercises the cross-process refresh lock must be named
  tests/cache-refresh-lock-<what>.test.ts and added to the test:locks script in
  package.json. npm test excludes that prefix, so a lock test placed anywhere else
  runs under the full worker pool and fails intermittently; one that matches the prefix
  but is missing from test:locks never runs at all.

### The full suite is the gate

Before opening or updating a PR, run npm test on your branch and on main, and compare (cd app && npm test if your change touches the Electron app). Your branch must introduce zero new failures. Listing only your own new tests as verification is not verification; the regressions we catch are almost always in tests the author never ran. For mac/ changes the same applies to swift test run from mac/.

## Commit Message Format

Short imperative subject, optional body. Examples from git log:

```
Enhance GNOME extension with scrollable UI, dark mode, charts, and performance fixes
Add table column headers, oneshot placeholder, currency picker dropdown
```

### No AI Co-Author Trailers

The .github/workflows/block-claude-coauthor.yml workflow rejects any PR whose commits contain a Co-authored-by: ... claude ... or ... anthropic ... trailer. You may use AI tools to help write code, but strip the co-author line before pushing.

If a flagged PR rejects on this check, the workflow prints the exact rebase command to fix it.

## Before You Start

Comment on the issue first. Before writing code for a feature or new provider, leave a comment on the relevant issue saying what you plan to do. Wait for a maintainer to confirm the approach. Unsolicited PRs that duplicate work already in progress or take an incompatible approach will be closed.

One PR at a time. We will not review a second PR from you until the first is merged or closed. This keeps the review queue manageable and ensures each contribution gets proper attention.

Respond to review before writing more code. If a maintainer posts findings on your PR, nothing new from you gets reviewed until you have addressed or answered them. Do not open PRs stacked on top of a branch with an unanswered review or known failing tests; a fix that lands above the bug it fixes means the PR below it was never mergeable.

You are accountable for what your agent submits. Using AI agents to write PRs is fine; we do it too. But every PR carries your name, and "my agent generated it" is not a response to review findings. If your agent produces PRs faster than you can verify them against the full suite, slow the agent down.
