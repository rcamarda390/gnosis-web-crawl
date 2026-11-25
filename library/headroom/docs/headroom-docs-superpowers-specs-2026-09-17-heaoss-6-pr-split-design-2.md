---
title: "HEAOSS-6 Pull Request Split Design: PR 3: Qualification Evidence Contracts"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/superpowers/specs/2026-09-17-heaoss-6-pr-split-design.md
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use HEAOSS-6 Pull Request Split Design: PR 3: Qualification Evidence Contracts."
relates_to:
  - by-subject/headroom/docs/headroom-docs-superpowers-specs-2026-09-17-heaoss-6-pr-split-design.md
  - by-subject/headroom/docs/headroom-docs-superpowers-specs-2026-09-17-heaoss-6-pr-split-design-3.md
---

# HEAOSS-6 Pull Request Split Design

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/superpowers/specs/2026-09-17-heaoss-6-pr-split-design.md · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use HEAOSS-6 Pull Request Split Design: PR 3: Qualification Evidence Contracts.

## PR 3: Qualification Evidence Contracts

### Scope

- Add candidate-manifest, benchmark-result-reference, integration-result,
  gate-result, and qualification-manifest schemas.
- Add one valid example for every schema.
- Extend contract tests to validate every example, reject malformed identities,
  enforce pass/fail invariants, enforce Gate B runtime-payload equivalence, and
  reject unsupported schema versions.

### Value at Merge

Qualification producers and consumers have a complete, machine-validated
evidence interchange format. The contracts are independently useful without
the candidate workflow and can be adopted by later qualification lanes.

### Validation

- uv run --extra dev pytest tests/test_release_contracts.py -q
- uv run --extra dev ruff check tests/test_release_contracts.py
- Validate that all relative $ref targets resolve from the checked-in schema
  registry.

## PR 4: Candidate Manifest CLI

### Scope

- Add scripts/candidate_manifest.py with inventory, create, and verify
  commands.
- Add .candidate/ to .gitignore for local command output.
- Add focused tests for deterministic ordering, hashes, sizes, package/version
  identity, source SHA, producer repository/workflow/run identity, rollout
  identity, safe qualification eligibility, schema versions, missing files,
  changed bytes, and unsupported embedded schemas.

### Value at Merge

Maintainers can create and independently verify immutable candidate manifests
locally or from any later CI workflow. The CLI is fully functional before it is
wired into GitHub Actions.

### Validation

- uv run --extra dev pytest tests/test_candidate_manifest.py tests/test_release_contracts.py -q
- uv run --extra dev ruff check scripts/candidate_manifest.py tests/test_candidate_manifest.py
- uv run --extra dev mypy scripts/candidate_manifest.py

## PR 5: Read-Only Release Build Workflow

### Scope

- Extract version resolution, package construction, the cross-platform wheel
  matrix, distribution collection, and smoke imports from release.yml into
  the reusable release-build.yml workflow.
- Make release.yml call the reusable workflow, then retain all publishing and
  release creation in release.yml.
- Ensure every publisher waits for the complete build/smoke group.
- Preserve the release workflow entry points and published outputs.
- Update release workflow tests and release documentation to describe the new
  boundary.

### Value at Merge

The production release uses a reusable, contents-read-only build boundary with
no publishing job in its call tree. This is immediately useful even without the
candidate workflow and removes duplicated future build logic.

### Validation

- uv run --extra dev pytest tests/test_release_workflows.py -q
- actionlint .github/workflows/release.yml .github/workflows/release-build.yml
- Hosted PR dry-run must complete all platform builds and smoke-import jobs;
  publishing jobs must remain skipped.
