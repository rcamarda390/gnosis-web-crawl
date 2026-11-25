---
title: "Code Analysis PR 419 validation"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/review-evidence/code-analysis-419.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Code Analysis PR 419 validation."
relates_to:
  - by-subject/archify/docs/archify-docs-review-evidence-code-analysis-419-2.md
---

# Code Analysis PR 419 validation

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/review-evidence/code-analysis-419.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Code Analysis PR 419 validation.

## P1/P2 working-tree verification (2026-09-17)

The PR branch now includes upstream dev at 31bfbc8 through local merge
1cce859. The fixes below were tested as uncommitted working-tree changes after
that merge, on Windows with Node 24.19.0. This is not final-head remote CI evidence.

- P1: JS/TS and Python extraction explicitly identifies working-tree results.
  HEAD is only baseRevision; source panels retain the parsed text, and results
  cannot generate commit-based source links. A snapshot digest pairs graphs and
  findings with their captured facts. Dirty, untracked, post-extraction edits,
  removed source files, and non-Git extraction are covered.
- P2: changing or removing the authored JSON after startup returns HTTP 409 with
  analysis/architecture-changed. The page asks the reader to regenerate the
  diagram. Original input bytes are never rewritten, and cached responses are
  checked too.

Passed: node --test archify/modules/code-analysis/test/source-identity.test.mjs archify/modules/code-analysis/test/interactive.test.mjs (6 tests).
Passed with ARCHIFY_CHROME pointing to Chrome: node --test archify/test/code-analysis-browser.test.mjs archify/test/code-analysis.test.mjs archify/test/start.test.mjs (5 top-level tests, including the complete module regression subprocess).
The Chrome test verifies the exact changed-architecture notification and the
button, finding, captured-source panel, and return-to-diagram flow. It is
registered in the shared browser gate; the entire browser gate was not run.

## P1/P2 working-tree verification (2026-09-17) (cont. 1)

npm test completed with 1,571 passed, 12 failed, and 72 skipped. The Skill-length
failure was subsequently fixed and its packaged skill puts targeted check
passed. The other failures concern missing unzip, Bash/path handling in the
Star History and archive-build checks, and eight Git null-device fixture failures
on Windows. The full suite was not repeated after the documentation correction.
git diff --check passed. The release ZIP has not been rebuilt, no new perceptual
visual acceptance is claimed, and no changes have been pushed for remote CI.

## Latest merged-source verification

The remote PR merged main while these fixes were being validated. That update was preserved in merge commit a3ec5820050c8cf966a85526e40361410fd8f973.

A clean Ubuntu/Node 22.23.2 run on that source, with its freshly rebuilt archive, completed 1,372 tests: 1,323 passed, 1 failed, and 48 skipped. The sole failure was the Chinese README line budget after combining the upstream additions and the module link. The link was folded into the existing contribution paragraph, and this targeted check then passed:

```sh
node --test --test-name-pattern="README stays scannable" archify/test/readme-showcase.test.mjs
```

No runtime code changed after that full run. The full suite was not repeated for the final repository-only README/evidence edits. The archive was regenerated from the clean merged source; its SHA-256 is 305d4f6c4a026862acd155d94d9884824cc2b8b932b24d3ab987d6e3f9e6a4b4.

The browser flow below was also rerun against the merged Viewer: source line 34, context scrolling, and toggling analysis off passed. Source-panel screenshots were inspected again. This latest run supersedes the pre-merge evidence below where upstream behavior changed; the earlier results remain identified by their original revision.

## Pre-merge verification

Runtime and package revision: e2700b0fe5528d8a1639ce7eaa2ac7d80dd7fe5f.
Comparison base for these fixes: dec33fa941d3f35a4b9e36c73dd0b41d89b3e3d2.
This evidence document is a subsequent documentation-only change and is outside the packaged skill.
