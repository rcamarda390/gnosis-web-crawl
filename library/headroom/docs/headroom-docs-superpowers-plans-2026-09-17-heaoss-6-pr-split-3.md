---
title: "HEAOSS-6 Pull Request Split Implementation Plan: Task 5: Read-Only Release Build Workflow"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/superpowers/plans/2026-09-17-heaoss-6-pr-split.md
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use HEAOSS-6 Pull Request Split Implementation Plan: Task 5: Read-Only Release Build Workflow."
relates_to:
  - by-subject/headroom/docs/headroom-docs-superpowers-plans-2026-09-17-heaoss-6-pr-split.md
  - by-subject/headroom/docs/headroom-docs-superpowers-plans-2026-09-17-heaoss-6-pr-split-2.md
---

# HEAOSS-6 Pull Request Split Implementation Plan

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/superpowers/plans/2026-09-17-heaoss-6-pr-split.md · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use HEAOSS-6 Pull Request Split Implementation Plan: Task 5: Read-Only Release Build Workflow.

## Task 5: Read-Only Release Build Workflow

Files:
- Create: .github/workflows/release-build.yml
- Modify: .github/workflows/release.yml
- Modify: tests/test_release_workflows.py
- Modify: docs/content/docs/releases.mdx

Interfaces:
- Consumes: Existing release build and smoke jobs.
- Produces: Reusable workflow_call accepting source_sha, manual_version, and release_tag, with version/npm/canonical outputs and retained artifacts.

- [ ] Step 1: Create the branch and restore the reviewed extraction

Create jd/heaoss-6-05-read-only-release-build, then restore the four declared
paths from upstream/pr-3382.

- [ ] Step 2: Validate workflow structure and release invariants

Run: uv run --extra dev pytest tests/test_release_workflows.py -q

Run: actionlint .github/workflows/release.yml .github/workflows/release-build.yml

Expected: 50 or more release workflow tests pass and actionlint emits no findings.

- [ ] Step 3: Commit, push, and open draft PR 5 targeting PR 4's branch

Commit as refactor(release): extract read-only build workflow.

## Task 6: Immutable Candidate Workflow

Files:
- Create: .github/workflows/candidate-artifact.yml
- Create: tests/test_candidate_workflow.py
- Modify: docs/content/docs/releases.mdx

Interfaces:
- Consumes: Task 4 CLI and Task 5 reusable workflow.
- Produces: A manual exact-main-SHA candidate artifact and independently verified retained bytes.

- [ ] Step 1: Create the branch and restore candidate orchestration

Create jd/heaoss-6-06-immutable-candidate-workflow, then restore the workflow
and test from upstream/pr-3382. Reconcile the release documentation so only
candidate-specific additions remain in this branch.

- [ ] Step 2: Run cumulative focused validation

Run: uv run --extra dev pytest tests/test_candidate_workflow.py tests/test_candidate_manifest.py tests/test_release_contracts.py tests/test_release_workflows.py -q

Run: uv run --extra dev ruff check scripts/candidate_manifest.py tests/test_candidate_manifest.py tests/test_candidate_workflow.py tests/test_release_contracts.py tests/test_release_workflows.py

Run: uv run --extra dev mypy scripts/candidate_manifest.py

Run: actionlint .github/workflows/candidate-artifact.yml .github/workflows/release-build.yml .github/workflows/release.yml

Expected: 96 focused tests or the current-main-adjusted equivalent pass; lint,
types, and workflow validation exit 0.

- [ ] Step 3: Audit cumulative equivalence

```powershell
git diff --stat upstream/pr-3382...HEAD
git diff upstream/pr-3382 HEAD -- .github docs/adr docs/content/docs/releases.mdx release scripts tests/test_candidate_manifest.py tests/test_candidate_workflow.py tests/test_release_contracts.py tests/test_release_workflows.py pyproject.toml uv.lock .gitignore
```

Expected: only the approved split documents and intentional current-main
reconciliation differ. Investigate and document every other difference.

- [ ] Step 4: Commit, push, and open draft PR 6 targeting PR 5's branch

Commit as feat(release): build immutable exact-SHA candidates.

## Task 7: Link the Stack and Supersede PR #3382

Files:
- Modify: GitHub draft PR bodies only.

Interfaces:
- Consumes: URLs and exact head/base SHAs for all six draft PRs.
- Produces: Navigable stack metadata and a non-destructive supersession notice on #3382.

- [ ] Step 1: Update each draft body with complete previous/next links

Use gh pr edit and verify the rendered bodies with gh pr view --json body.

- [ ] Step 2: Convert #3382 to draft and prepend the supersession notice

The notice must link all six drafts and retain the prior validation history
below it. Do not close #3382.

- [ ] Step 3: Verify authoritative GitHub state

Run gh pr view for all seven PRs and verify draft status, base branch, head
branch, mergeability, and URLs. Confirm every new PR head SHA matches the pushed
local branch.

- [ ] Step 4: Report hosted-check status without claiming unobserved success

List terminal, pending, or failing checks for each exact head. Hosted checks may
continue after handoff; local validation and PR creation are required before
the task is reported complete.
