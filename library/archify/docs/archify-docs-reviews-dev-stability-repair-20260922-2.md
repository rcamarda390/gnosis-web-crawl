---
title: "Dev stability repair, 2026-09-22: Corrections to the initial audit"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/reviews/dev-stability-repair-20260922.md
last_reviewed: 2026-11-25
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use Dev stability repair, 2026-09-22: Corrections to the initial audit."
relates_to:
  - by-subject/archify/docs/archify-docs-reviews-dev-stability-repair-20260922.md
---

# Dev stability repair, 2026-09-22

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/reviews/dev-stability-repair-20260922.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-11-25 · Task: Use Dev stability repair, 2026-09-22: Corrections to the initial audit.

## Corrections to the initial audit

The initial main alias-test failure did not prove an input overwrite or a
security vulnerability. Its fixed sleep allowed the parent to change the alias
after a safe commit. The failure log lacked ordering and final-file evidence.
The repaired test establishes ordering and retains the input-preservation
assertion; no corruption claim is made from the previous flaky result.

The initial local ZIP mismatch was also environmental. Rebuilding unchanged dev
with the official Node 22.23.2 binary reproduces the committed SHA-256 exactly:
e3bdf376f0b00ab144451f78ab7e681f058bb50e5a4978f38d66f5aff0af070e.
The current CI used Node 22.23.2 as well. A different local Node build is not
evidence of stale package contents.

## Verification

Focused repair checks completed before integration:

- Workflow migration: 30 passing; meta-output contract: 13 passing.
- Opener/CLI: 125 passing and one native-Windows skip on macOS.
- Preview plus visual-check: 104 passing and one native-Windows skip.
- Deterministic alias test: ten repeated passes; output-path suite: 40 passing.
- Chrome transport and visual-check: 77 passing. Route Probe: 9/9 with natural
  exit on both Node 22.23.2 and Node 26.8.1.
- Combined website: Astro check/build and 7/7 migration/public-staging tests.
- Combined generated validators, viewer, brand marks, release identity and all
  golden render/schema checks passed.
- Recovery and existing atomic-write suite: 52 passing, including malformed or
  moved records, new claimants, parent swaps and interrupted recovery.

## Combined-candidate verification

- Real Chrome shared gate: 227 passing, no failures or skips, natural process
  exit (511.6 seconds). This run started at a4bed379; subsequent changes were
  CI/test contracts, delivery documentation, recovery CLI argument handling and
  non-behavioral lexical-capability annotations, not Viewer/browser code.
- Website: Astro check and build passed; 7/7 parity/public-staging cases passed.
  Check reported two deprecated-copy-API hints, zero errors or warnings.
- First full combined run: 2,137 tests, 2,063 passing, five failures and 69
  platform/browser-gate skips. The five failures exposed duplicated CI browser
  steps, the expanded site-asset inventory, an obsolete exact README phrase,
  the delivery-contract phrase, and unannotated recovery capability equality.
  These were repaired without removing their behavioral assertions.
- Follow-up checks: browser gate/scope/action pins 10/10; Pages/Windows contract
  1/1; asset/onboarding contracts 14/14; adjacent website/readme contracts 19/19;
  delivery contract plus migration 41/41; path boundary/recovery/atomic writes
  59/59; output paths 40/40.
- Extracted archive at a4bed379 passed the standard dependency-free package
  smoke, real recovery fixture, and explicit-output migration followed by
  validate/render/check. Later packaged documentation and recovery CLI argument
  changes require the final archive rebuild and freshness gate.

The final rerun, final archive receipt and cross-platform CI status belong to the
submitted PR's exact-head checks and verification receipt. This source report
records the investigation and local integration evidence, not a release claim.
Counts overlap and must not be summed as unique coverage. Native Windows behavior
is established by Windows CI, not macOS skips.
