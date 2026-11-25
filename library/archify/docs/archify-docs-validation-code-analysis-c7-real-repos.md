---
title: "C7 external diagnostics: real-project validation"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-c7-real-repos.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use C7 external diagnostics: real-project validation."
relates_to:
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos-2.md
---

# C7 external diagnostics: real-project validation

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-c7-real-repos.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use C7 external diagnostics: real-project validation.

Native runs recorded: 2026-11-11. Default-severity follow-up approved: 2026-11-12. Original reviewed base: labs/code-analysis commit 10a608a743be58ede8069959cc6e502175677d7c. This record separates actual native tool runs, authored contract tests, illustrative prototypes and subsequent real-viewer checks. All were run against the evolving C7 working tree; earlier passing results are reused for their unchanged scope, not relabeled as final-commit or later-target-base validation. This independent draft PR is not a complete release gate or a replacement for another open proposal.

The two upstream checkouts remained unchanged and clean. Their configured lint rules were retained. Tool generation ran explicitly during this validation; Archify's import/check/task paths only read the resulting files and did not execute their recorded commands.

## Source and tool identities: historical source policy

| Project and fixed source | Tool and configuration | Actual scan | Imported result |
|---|---|---|---|
| [Understand-Anything 4e6d3299](https://github.com/Egonex-AI/Understand-Anything/tree/4e6d3299017a7432da15957874992837a315c5b4) | ESLint 9.39.4; unchanged eslint.config.mjs; direct runtime versions match upstream pnpm-lock.yaml | 304 checked JS/TS/config source files; 0 findings | 0 findings; source binding verified; complete declared scope; repeated import comparable |
| [Trail of Bits skills 711af095](https://github.com/trailofbits/skills/tree/711af095215ad4ecde5b90cd1d0124b3f1c4ca9e) | Ruff 0.14.13, the root .pre-commit-config.yaml pin; existing root and nested configurations | 190 selected files (175 Python and 15 TOML); 0 findings | 0 findings; source binding verified; repeated import comparable |
| Same Trail of Bits source, isolated copy | Ruff 0.17.1; same configuration inputs; this version is also pinned by a nested plugin's development group, but is not the root CI version | 191 selected files; 77 findings | All 77 imported as error under the then-effective source policy; source binding verified; repeated import comparable; real-data task/export/refresh sequence completed |

The 0.17.1 row is a compatibility probe with a newer tool version. Its additional diagnostics are source-tool claims, not independently reviewed defects or evidence that canonical upstream lint fails. File discovery also differs between the two Ruff versions; their scope counts must not be presented as the same scan.

These runs predate the warning-cap default. At that time omitted severity selected source mapping; the same mapping now requires explicit external.severity: "source". The original 77-error artifacts are preserved as source-mode evidence rather than relabeled as a new default-mode run.

## Source and tool identities: historical source policy (cont. 1)

ESLint ran over unchanged source/config copies with an isolated npm runtime: @eslint/js@9.39.4, eslint@9.39.4, typescript-eslint@8.59.4, globals@17.6.0, typescript@5.9.3. The isolated package lock pins the transitive runtime used here; this was not a complete installation of the upstream pnpm workspace.

Ruff used an isolated uv cache and --no-cache. For the copied 0.17.1 run, its own --show-files output was checked against the original scope. Generation-time file byte hashes were captured around the scan, and configuration input hashes plus observed tool versions were recorded in source manifests. These manifests provide the C7 source binding; import-time hashes alone would not prove report freshness.
