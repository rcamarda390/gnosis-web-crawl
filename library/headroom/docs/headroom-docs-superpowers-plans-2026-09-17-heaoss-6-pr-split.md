---
title: "HEAOSS-6 Pull Request Split Implementation Plan"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/superpowers/plans/2026-09-17-heaoss-6-pr-split.md
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use HEAOSS-6 Pull Request Split Implementation Plan."
relates_to:
  - by-subject/headroom/docs/headroom-docs-superpowers-plans-2026-09-17-heaoss-6-pr-split-2.md
---

# HEAOSS-6 Pull Request Split Implementation Plan

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/superpowers/plans/2026-09-17-heaoss-6-pr-split.md · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use HEAOSS-6 Pull Request Split Implementation Plan.

> For agentic workers: REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (- [ ]) syntax for tracking.

Goal: Replace PR #3382 with six focused draft pull requests whose cumulative tip preserves its reviewed HEAOSS-6 behavior.

Architecture: Build a linear Git branch stack from current upstream main. Each branch introduces one independently useful layer: decisions, policy contracts, evidence contracts, manifest tooling, reusable release builds, then candidate orchestration.

Tech Stack: Git, GitHub CLI, Python 3.13, pytest, JSON Schema 2020-12, GitHub Actions, Ruff, mypy, actionlint

Spec: docs/superpowers/specs/2026-09-17-heaoss-6-pr-split-design.md

## Global Constraints

- The first branch is based on current upstream main; each later branch is based on its immediate predecessor.
- Every pull request is opened as a draft and targets the preceding branch.
- The original PR #3382 stays unchanged until all six drafts and the cumulative-equivalence audit exist.
- No unrelated merge-commit changes from PR #3382 may enter the new stack.
- Release publishing behavior remains intact after every executable slice.
- Every PR body states Part of HEAOSS-6; split from #3382. and identifies its stack position.

## Task 1: Release Qualification Decisions

Files:
- Create: docs/adr/0001-main-release-branch-semantics.md
- Create: docs/adr/0002-release-artifact-identity.md
- Create: docs/adr/0003-a1-b-release-benchmark.md
- Create: docs/adr/0004-black-box-release-benchmarks.md
- Create: docs/adr/0005-release-overrides-and-fail-closed-policy.md
- Existing: docs/superpowers/specs/2026-09-17-heaoss-6-pr-split-design.md
- Existing: docs/superpowers/plans/2026-09-17-heaoss-6-pr-split.md

Interfaces:
- Consumes: HEAOSS-6 decisions preserved on upstream/pr-3382.
- Produces: Stable terminology for source, artifact, rollout, policy, benchmark, and override identity used by later PRs.

- [ ] Step 1: Restore the five reviewed ADRs

```powershell
git checkout upstream/pr-3382 -- docs/adr/0001-main-release-branch-semantics.md docs/adr/0002-release-artifact-identity.md docs/adr/0003-a1-b-release-benchmark.md docs/adr/0004-black-box-release-benchmarks.md docs/adr/0005-release-overrides-and-fail-closed-policy.md
```

- [ ] Step 2: Verify documentation integrity

Run both git diff --check and git diff --cached --check; stop if either exits nonzero. The restore command stages the ADRs, so the cached check is required to inspect those files.
Run rg -n 'TB[D]|TO[D]O' against the five restored ADRs and this split's specification and plan. Exit 1 means no placeholders; exit 0 reports unresolved markers, and exit 2 is a scan error.
Expected: both whitespace checks exit 0 and no unresolved placeholder is present in these seven documents. Unrelated plans and ADRs are outside this slice's placeholder check.

- [ ] Step 3: Commit the documentation slice

```powershell
git add docs/adr docs/superpowers
git commit -m "docs(release): define qualification decisions"
```

- [ ] Step 4: Push and open draft PR 1

## Task 1: Release Qualification Decisions (cont. 1)

```powershell
git push -u origin jd/heaoss-6-01-release-qualification-decisions
gh pr create --repo headroomlabs-ai/headroom --draft --base main --head JerrettDavis:jd/heaoss-6-01-release-qualification-decisions --title "docs(release): define qualification decisions" --body-file <body-file>
```
