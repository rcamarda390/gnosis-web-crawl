---
title: "Explainer: a concise visual answer"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/specs/explainer.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Explainer: a concise visual answer."
relates_to:
  - by-subject/archify/docs/archify-docs-specs-explainer-2.md
---

# Explainer: a concise visual answer

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/specs/explainer.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Explainer: a concise visual answer.

## Product contract

An Agent's long answer is tiring to read and its main point is hard to find. Explainer puts the conclusion first, explains the reasons with structure and useful diagrams, and leaves room for visual refinement. This is a reading surface. The implementation uses Archify's own author format, renderer and native diagram runtime.

## Content model

diagram_type: "explainer" uses schema version 1. The document contains meta, answer, panels and sources.

- answer.summary: required direct conclusion.
- answer.reasons: optional flat list, at most four items.
- answer.scope: optional applicability and qualifications.
- Panels contain prose, list, checklist, comparison, callout, facts, metric, steps, chart, snippet, code, diff, image or native diagram blocks. Each panel and block has a stable ID.
- Charts compile a Mermaid chart fence, or read a CSV or JSON file next to the draft (@chart type=bar|line|pie data=… x=… y=…); the file is read inside the input directory and frozen at delivery.
- A native diagram node row may name source:<id>, tying the node to a repository source.
- meta.style picks one of four page styles (clean, editorial, product, swiss), each with light and dark palettes; readers may switch, and print uses the light palette.
- Sources contain a title and optional safe URL or repository position (path, lines, revision). Sources are a numbered footer list. Code blocks load committed Git bytes from their source location.
- Internal revisions support patch and delivery identity. They are not displayed.

A restricted Markdown draft compiles to the same JSON model. The first paragraph after # title is the summary; an immediately following flat bullet list supplies reasons; @answer scope="..." supplies the applicability line. Detailed grammar and examples live in [the authoring guide](https://github.com/tt-a1i/archify/blob/HEAD/archify/references/explainer-authoring.md).

## Board layout

The conclusion is the first item inside .board, with id="answer" and classes panel answer-panel spanN. There is no separate conclusion banner.

| Content | Preferred columns | Minimum |
| --- | ---: | ---: |
| Conclusion | 5 | 4 |
| Comparison | 7; 8 if more than three total columns | 6; 7 |
| Diagram | 8; 12 if its viewBox exceeds 1000 units | same |
| Code or diff | 8 | 7 |
| Snippet | 5, 6 or 8 by longest line | 4, 6 or 7 |
| Steps, list, short prose | 4 | 4 |

The static board packs in document order and lets panels shrink toward their minimum to finish a row. Spare columns go to the flexible panel with the most content. Authored spans are preserved exactly; when every panel in a partial row has a fixed span, an inert spacer completes it.

On desktop widths the reader script re-plans the board from measured heights. Each panel is measured at every allowed span. A row is a set of columns totalling 12; a column holds one panel or two consecutive panels stacked. The plan minimises page height plus unused cell area, penalises text set wider than a comfortable measure, rejects spans that clip tables or code, and derives each diagram's minimum span from its smallest label and the reading floor. Source order and the top-left conclusion are kept. Without JavaScript, below 1100 px, and in print, the static spans apply.

A panel whose steps point into its one diagram reads them side by side: steps on the left, the diagram on the right, sized so its smallest label stays at the reading floor and kept in view while the steps scroll. Without room for 320 px of steps beside it, the diagram wraps above them. A diagram that cannot reach the floor at the page width shows a notice, and the board is planned again so the notice does not clip its panel.
