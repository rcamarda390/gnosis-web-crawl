---
title: "HEAOSS-6 Pull Request Split Design: PR 6: Immutable Candidate Workflow"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/superpowers/specs/2026-09-17-heaoss-6-pr-split-design.md
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use HEAOSS-6 Pull Request Split Design: PR 6: Immutable Candidate Workflow."
relates_to:
  - by-subject/headroom/docs/headroom-docs-superpowers-specs-2026-09-17-heaoss-6-pr-split-design.md
  - by-subject/headroom/docs/headroom-docs-superpowers-specs-2026-09-17-heaoss-6-pr-split-design-2.md
---

# HEAOSS-6 Pull Request Split Design

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/superpowers/specs/2026-09-17-heaoss-6-pr-split-design.md · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use HEAOSS-6 Pull Request Split Design: PR 6: Immutable Candidate Workflow.

## PR 6: Immutable Candidate Workflow

### Scope

- Add candidate-artifact.yml as a manual workflow accepting only a full SHA
  reachable from authoritative main.
- Call release-build.yml directly under contents: read permissions.
- Produce a deterministic artifact inventory and X-001A candidate manifest.
- Verify the manifest before upload, download the retained artifact in a
  separate job, and verify the exact bytes again.
- Reject wrong source, repository, producer, workflow, run, attempt,
  package/version, filename, size, digest, rollout identity, unsafe rollout,
  qualification-ineligible rollout, or unsupported schema.
- Add focused structural workflow tests and document the candidate workflow.

### Value at Merge

Maintainers can build and retain an immutable release candidate from an exact
commit on authoritative main without exposing publishing permissions. The
same bytes are verified independently after artifact retention.

### Validation

- uv run --extra dev pytest tests/test_candidate_workflow.py tests/test_candidate_manifest.py tests/test_release_contracts.py tests/test_release_workflows.py -q
- uv run --extra dev ruff check scripts/candidate_manifest.py tests/test_candidate_manifest.py tests/test_candidate_workflow.py tests/test_release_contracts.py tests/test_release_workflows.py
- uv run --extra dev mypy scripts/candidate_manifest.py
- actionlint .github/workflows/candidate-artifact.yml .github/workflows/release-build.yml .github/workflows/release.yml
- Hosted fork validation must build all five platform targets, run all smoke
  jobs, emit the candidate, download it independently, and verify its bytes.
  No publishing job may run.

## Reconstruction Method

For each branch, restore only the files or coherent hunks assigned to that pull
request from PR #3382's reviewed tip. Where one original test file spans two
stack positions, split its tests by the behavior introduced at that position.
Commit and validate each branch before creating the next branch from it.

After PR 6, compare its cumulative tree to PR #3382 with git diff, allowing
only this specification and any necessary stack metadata. Review every
remaining difference rather than assuming equivalence from file counts.

## Draft Pull Request Format

Each draft body must include:

- Stack: N of 6 and links to adjacent draft PRs when available.
- The branch/base relationship.
- A concise statement of the independently deliverable value.
- Exact local validation results for that branch.
- A note that hosted validation is pending or a link to its exact run.
- Part of HEAOSS-6; split from #3382.
- Runtime rollout safety and rollback notes appropriate to the slice.

## Original PR Transition

Keep #3382 unchanged until all six draft heads exist and the cumulative tip has
passed local equivalence and validation checks. Then convert #3382 to draft and
replace its leading status section with a supersession notice linking the six
drafts. Do not close it until the stack is confirmed visible and complete; its
existing discussion and hosted validation remain useful review evidence.

## Completion Criteria

The split is complete only when:

1. Six draft PRs exist with the topology above.
2. Every PR diff contains only its declared slice and has passing focused local
   validation.
3. PR 5 demonstrates unchanged release build/smoke behavior with publication
   skipped on PR validation.
4. PR 6 demonstrates candidate creation and independent byte verification with
   no publishing permissions or publishing jobs in its call tree.
5. The cumulative PR 6 tree is reconciled against PR #3382 and every difference
   is documented and intentional.
6. PR #3382 is a draft with a supersession notice linking the complete stack.
