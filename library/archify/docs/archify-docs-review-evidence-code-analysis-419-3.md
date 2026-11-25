---
title: "Code Analysis PR 419 validation: Browser and visual evidence"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/review-evidence/code-analysis-419.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Code Analysis PR 419 validation: Browser and visual evidence."
relates_to:
  - by-subject/archify/docs/archify-docs-review-evidence-code-analysis-419.md
  - by-subject/archify/docs/archify-docs-review-evidence-code-analysis-419-2.md
---

# Code Analysis PR 419 validation

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/review-evidence/code-analysis-419.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Code Analysis PR 419 validation: Browser and visual evidence.

## Browser and visual evidence

Input: the local AI Voice Assistant project at revision 591f6bc, with its authored architecture JSON and explicit overlay map. Start from the repository root using:

```sh
node archify/bin/archify.mjs start "<ai-voice-project>" --ir "<ai-voice.manual.architecture.json>" --map "<ai-voice.overlay-map.json>" --language py
```

Comparison conditions: Edge/Chromium, 1440 x 1000 viewport, Light theme, Classic preset, 100% displayed zoom, same input and page session before/after analysis.

Automated browser actions and results:

1. Open the printed URL and click Code Analysis: the analysis toggle appears and the layer is enabled.
2. Select ASR service, then Hub module: the detail panel opens.
3. Click the visible asr/correct.py:34 source link: the right source panel highlights line 34, containing from tools.search import lexicon.
4. Scroll the source container: scroll position changes, confirming context navigation.
5. Toggle Code Analysis off: the page reports data-bauify="off".

The fresh-server automated regression separately verifies that no extraction occurs before the request, checks the request authorization boundary, and verifies the original delivered HTML remains unchanged.

Perceptual review: inspected before/after and source-panel screenshots locally. The Hub detail connectors stay between module boxes, and the source panel displays the selected line with context. This is a limited desktop check, not a claim of full responsive or accessibility coverage. The analysis hint overlays part of the header in the overview screenshot; this existing layout behavior was not changed in these fixes. Narrow viewports, other themes, and other browsers were not visually reviewed. Project-source screenshots and generated analysis artifacts are not included in this PR.

Required remote CI and maintainer review still apply.
