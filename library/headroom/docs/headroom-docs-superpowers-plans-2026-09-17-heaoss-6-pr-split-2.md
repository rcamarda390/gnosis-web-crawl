---
title: "HEAOSS-6 Pull Request Split Implementation Plan: Task 2: Shared Policy Contracts"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/superpowers/plans/2026-09-17-heaoss-6-pr-split.md
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use HEAOSS-6 Pull Request Split Implementation Plan: Task 2: Shared Policy Contracts."
relates_to:
  - by-subject/headroom/docs/headroom-docs-superpowers-plans-2026-09-17-heaoss-6-pr-split.md
  - by-subject/headroom/docs/headroom-docs-superpowers-plans-2026-09-17-heaoss-6-pr-split-3.md
---

# HEAOSS-6 Pull Request Split Implementation Plan

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/superpowers/plans/2026-09-17-heaoss-6-pr-split.md · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use HEAOSS-6 Pull Request Split Implementation Plan: Task 2: Shared Policy Contracts.

## Task 2: Shared Policy Contracts

Files:
- Create: release/contracts/common.schema.json
- Create: release/contracts/policy.schema.json
- Create: release/contracts/examples/policy.valid.json
- Create: release/contracts/README.md
- Modify: pyproject.toml
- Modify: uv.lock
- Create: tests/test_release_contracts.py

Interfaces:
- Consumes: ADR terminology from Task 1.
- Produces: JSON Schema definitions referenced as common.schema.json#/$defs/... and a complete policy.schema.json consumer.

- [ ] Step 1: Create the stacked branch and restore contract sources

```powershell
git switch -c jd/heaoss-6-02-release-policy-contracts
git checkout upstream/pr-3382 -- release/contracts/common.schema.json release/contracts/policy.schema.json release/contracts/examples/policy.valid.json release/contracts/README.md pyproject.toml uv.lock
```

- [ ] Step 2: Add focused policy contract tests

Extract the schema-registry helpers and policy-specific cases from PR #3382's
tests/test_release_contracts.py. The resulting test file must load local
schemas through referencing.Registry, validate policy.valid.json, reject an
unknown schema version, and enforce policy pass/fail invariants.

- [ ] Step 3: Validate and commit

Run: uv lock --check

Run: uv run --extra dev pytest tests/test_release_contracts.py -q

Run: uv run --extra dev ruff check tests/test_release_contracts.py

Expected: all commands exit 0.

```powershell
git add release/contracts tests/test_release_contracts.py pyproject.toml uv.lock
git commit -m "feat(release): define versioned policy contracts"
```

- [ ] Step 4: Push and open draft PR 2 targeting PR 1's branch

Use title feat(release): define versioned policy contracts and base
jd/heaoss-6-01-release-qualification-decisions.

## Task 3: Qualification Evidence Contracts

Files:
- Create: release/contracts/benchmark-result-ref.schema.json
- Create: release/contracts/candidate-manifest.schema.json
- Create: release/contracts/gate-result.schema.json
- Create: release/contracts/integration-result.schema.json
- Create: release/contracts/qualification-manifest.schema.json
- Create: matching files under release/contracts/examples/
- Modify: tests/test_release_contracts.py

Interfaces:
- Consumes: common.schema.json definitions and the release policy contract.
- Produces: Complete evidence formats used by candidate tooling and future qualification lanes.

- [ ] Step 1: Create the branch and restore all remaining schemas/examples

Create jd/heaoss-6-03-qualification-evidence-contracts from Task 2, then
restore the declared files from upstream/pr-3382.

- [ ] Step 2: Restore the complete reviewed contract test suite

```powershell
git checkout upstream/pr-3382 -- tests/test_release_contracts.py
```

- [ ] Step 3: Validate and commit

Run: uv run --extra dev pytest tests/test_release_contracts.py -q

Run: uv run --extra dev ruff check tests/test_release_contracts.py

Expected: all contract examples and negative invariants pass.

Commit as feat(release): add qualification evidence contracts.

- [ ] Step 4: Push and open draft PR 3 targeting PR 2's branch

## Task 4: Candidate Manifest CLI

Files:
- Create: scripts/candidate_manifest.py
- Create: tests/test_candidate_manifest.py
- Modify: .gitignore

Interfaces:
- Consumes: release/contracts/candidate-manifest.schema.json and common definitions.
- Produces: inventory, create, and verify CLI commands used by Task 6.

- [ ] Step 1: Create the branch and restore reviewed CLI files

Create jd/heaoss-6-04-candidate-manifest-cli, then restore the three declared
paths from upstream/pr-3382.

- [ ] Step 2: Validate behavior and types

Run: uv run --extra dev pytest tests/test_candidate_manifest.py tests/test_release_contracts.py -q

Run: uv run --extra dev ruff check scripts/candidate_manifest.py tests/test_candidate_manifest.py

Run: uv run --extra dev mypy scripts/candidate_manifest.py

Expected: all commands exit 0.

- [ ] Step 3: Commit, push, and open draft PR 4 targeting PR 3's branch

Commit as feat(release): add immutable candidate manifest verifier.
