---
title: "C7 external diagnostics: real-project validation: Native fixed-input Viewer comparison"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-c7-real-repos.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use C7 external diagnostics: real-project validation: Native fixed-input Viewer comparison."
relates_to:
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos.md
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos-6.md
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos-8.md
---

# C7 external diagnostics: real-project validation

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-c7-real-repos.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use C7 external diagnostics: real-project validation: Native fixed-input Viewer comparison.

## Native fixed-input Viewer comparison

The 2026-11-12 comparison uses a constructed two-file native fixture, not a fresh real-repository generation benchmark. The route is fixed-input Viewer presentation/export replay: base 10a608a743be58ede8069959cc6e502175677d7c versus the candidate working tree based on bdd477bb7f76dedb7975bf9ecb1b86018b3ed44d. The [comparison record](https://github.com/tt-a1i/archify/blob/HEAD/docs/assets/code-analysis-c7/review-20261112/native-viewer-comparison.json) contains the source, authored IR/map, input/file hashes, finding ids, DOM measurements and agent observations.

Both samples use the same input SHA-256 a68f2c17e5d693b117c8ce962eca12d7ece7c53971fc7c50744c53f397880eef, the same two structural errors and one complexity warning, and identical finding ids, severity and component mapping. Conditions are 1280×720, Light, Classic, Still, 100% zoom and a 420px reader. Both nodes' measured DOM geometry matches value for value.

| View | Base | Candidate |
|---|---|---|
| Overview | [Base overview](https://github.com/tt-a1i/archify/blob/HEAD/docs/assets/code-analysis-c7/review-20261112/native-base-overview.jpg) | [Candidate overview](https://github.com/tt-a1i/archify/blob/HEAD/docs/assets/code-analysis-c7/review-20261112/native-candidate-overview.jpg) |
| Native finding | [Base evidence](https://github.com/tt-a1i/archify/blob/HEAD/docs/assets/code-analysis-c7/review-20261112/native-base-finding.jpg) | [Candidate evidence](https://github.com/tt-a1i/archify/blob/HEAD/docs/assets/code-analysis-c7/review-20261112/native-candidate-finding.jpg) |

The main-thread Codex agent inspected all four images. It observed no unexpected change in diagram content, code evidence, highlighted line or task entry. Expected changes are the Browse findings entry, Problem → Finding navigation wording and the offline Accept control below the evidence. The entry adds about 48px to the overview: the second priority card needs more scrolling at this viewport, while the source evidence remains at the same visible position. These perceptual observations and the stated tradeoff are separate from the matching geometry; they do not claim human approval or acceptance of every mode, viewport or theme.

## Native fixed-input Viewer comparison (cont. 1)

The target later advanced to 91270ea08d53baf676bd2270d7805233a8798351 (#1320 and #1326). A [same-input replay](https://github.com/tt-a1i/archify/blob/HEAD/docs/assets/code-analysis-c7/review-20261112/native-viewer-base-refresh.json) found the new base's complete HTML and payload byte-identical to the original base, and the merged candidate byte-identical to the original candidate. The four fixed-condition screenshots above are therefore reused at their recorded capture state, not recaptured or claimed as new human approval. This native TypeScript fixture has no Git history and does not cover the incoming Go build-scope or Git-diff behavior.
