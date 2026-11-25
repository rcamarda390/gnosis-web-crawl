---
title: "HEAOSS-6 Pull Request Split Design"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/superpowers/specs/2026-09-17-heaoss-6-pr-split-design.md
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use HEAOSS-6 Pull Request Split Design."
relates_to:
  - by-subject/headroom/docs/headroom-docs-superpowers-specs-2026-09-17-heaoss-6-pr-split-design-2.md
---

# HEAOSS-6 Pull Request Split Design

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/superpowers/specs/2026-09-17-heaoss-6-pr-split-design.md · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use HEAOSS-6 Pull Request Split Design.

## Purpose

Replace the 3,279-line change in PR #3382 with a reviewable stack of six draft
pull requests. Every pull request must have one coherent deliverable, pass its
own focused validation, and leave the repository in a useful state if the stack
stops there.

The final stack must preserve the behavior and safety properties already
reviewed on PR #3382: versioned qualification evidence contracts, fail-closed
candidate manifest verification, exact-main-SHA builds, a read-only build call
tree, deterministic artifact inventory, and independent verification of the
retained candidate bytes.

## Constraints

- Base the first branch on the current upstream main.
- Stack every later branch on its immediate predecessor.
- Keep each pull request draft until the whole stack is reconstructed and its
  cumulative tip is equivalent to PR #3382, except for deliberate documentation
  and history changes described here.
- Do not modify or delete the original PR #3382 branch while constructing the
  stack.
- Do not include unrelated changes from merge commits or the dirty primary
  checkout.
- Preserve the release workflow's existing publish behavior at every executable
  step of the stack.
- Use conventional commit messages and include the HEAOSS-6 context and stack
  position in every pull request body.

## Stack Topology

| Position | Branch | Base | Deliverable |
| --- | --- | --- | --- |
| 1 | jd/heaoss-6-01-release-qualification-decisions | main | Release qualification ADRs and this split specification |
| 2 | jd/heaoss-6-02-release-policy-contracts | PR 1 branch | Shared evidence vocabulary and versioned release policy contract |
| 3 | jd/heaoss-6-03-qualification-evidence-contracts | PR 2 branch | Candidate, benchmark, integration, gate, and qualification evidence schemas |
| 4 | jd/heaoss-6-04-candidate-manifest-cli | PR 3 branch | Local candidate inventory, manifest creation, and fail-closed verification CLI |
| 5 | jd/heaoss-6-05-read-only-release-build | PR 4 branch | Reusable read-only build/smoke workflow used by the existing release pipeline |
| 6 | jd/heaoss-6-06-immutable-candidate-workflow | PR 5 branch | Manual exact-SHA candidate build, bundling, retention, and independent verification |

GitHub draft PRs use the preceding branch as their base. This makes each diff
show only its own deliverable while retaining an executable cumulative tip.

## PR 1: Release Qualification Decisions

### Scope

- Add ADR 0001 defining authoritative-main release semantics.
- Add ADR 0002 defining artifact and runtime-payload identity.
- Add ADR 0003 defining the A1/B benchmark comparison.
- Add ADR 0004 defining black-box release benchmarks.
- Add ADR 0005 defining overrides and fail-closed policy.
- Add this stack design document.

### Value at Merge

The repository gains an explicit, reviewable release-qualification model before
automation encodes it. No runtime or workflow behavior changes.

### Validation

- Markdown and formatting checks applicable to documentation.
- Confirm the ADRs contain no unresolved placeholders and agree on identity,
  policy, and override terminology.

## PR 2: Shared Policy Contracts

### Scope

- Add release/contracts/common.schema.json with shared identity, status,
  rollout, producer, environment, override, and equivalence definitions.
- Add release/contracts/policy.schema.json and its valid example.
- Add release/contracts/README.md covering schema versioning and validation.
- Add jsonschema>=4.23.0,<5.0 to the development dependencies and refresh
  uv.lock.
- Introduce the reusable schema loading and validation test helpers in
  tests/test_release_contracts.py, with positive and negative policy tests.

### Value at Merge

Policy authors can publish and validate a complete versioned release policy.
The shared vocabulary is exercised by a real consumer in the same pull request;
it is not unused scaffolding.

### Validation

- uv lock --check
- uv run --extra dev pytest tests/test_release_contracts.py -q
- uv run --extra dev ruff check tests/test_release_contracts.py
