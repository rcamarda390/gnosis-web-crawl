---
title: "archify README: Choose the right diagram (cont. 2)"
category: general
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use archify README: Choose the right diagram (cont. 2)."
relates_to:
  - by-subject/archify/general/archify-readme.md
  - by-subject/archify/general/archify-readme-8.md
  - by-subject/archify/general/archify-readme-10.md
---

# archify README

> Source: https://github.com/tt-a1i/archify/blob/HEAD/README.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use archify README: Choose the right diagram (cont. 2).

## Choose the right diagram (cont. 2)

Explore these examples: [ERD](https://archify.si/gallery/artifacts/orders.erd.html) · [Class](https://github.com/tt-a1i/archify/blob/HEAD/examples/class-payments-rendered.html) · [Tree](https://github.com/tt-a1i/archify/blob/HEAD/examples/tree-payment-platform-rendered.html) · [Timeline](https://github.com/tt-a1i/archify/blob/HEAD/examples/timeline-payment-incident-rendered.html) · [Waterfall](https://github.com/tt-a1i/archify/blob/HEAD/examples/waterfall-checkout-request-rendered.html). The Timeline and Waterfall examples use illustrative data; treat timestamps or durations as real only when they come from logs or traces.

Architecture examples: [web-app](https://github.com/tt-a1i/archify/blob/HEAD/examples/web-app.html) · [Archify pipeline](https://github.com/tt-a1i/archify/blob/HEAD/examples/archify-repo.html) · [grid placement](https://github.com/tt-a1i/archify/blob/HEAD/examples/archify-repo-grid.html) · [desktop agent](https://github.com/tt-a1i/archify/blob/HEAD/examples/maka-architecture.html)

</details>

## Why Archify

| Understand the structure | Walk through the story |
|---|---|
| Map components, workflows, and relationships from code or a description. | Explore nodes, follow paths, and share any view as a link. |
| Extend it your way | Share the result |
| Keep an editable source and build on the open-source code or generated HTML with your own interactions and use cases. | Share a self-contained HTML file or export images, video, and share cards. |

<details>
<summary>The engineering behind the experience</summary>

## Why Archify (cont. 1)

- Layout judgment, with automatic placement when you want it — the agent chooses hierarchy, spacing, routes, and emphasis. Architecture diagrams can opt into layout.mode: "auto", which places components from their relationships and keeps any positions and routes you author fixed, and shared automatic endpoints spread deterministically instead of piling arrows on one midpoint.
- Typed JSON IR — every renderer-backed mode has a schema and reproducible source.
- Atomic validation before delivery — schema, layout, HTML/SVG, route, and label-to-route clearance checks must all pass before a showcase artifact replaces the last known good output.
- Failures come with a repair receipt — validate --json and deliver --json return stable rule codes, the exact subject, measured evidence, and only supported repair controls instead of a Node stack or an unstructured retry guess.
- Last-good live preview — an optional desktop loop watches one JSON file, refreshes only after the latest candidate passes every gate, and keeps the previous verified diagram visible when a save is incomplete or invalid.
- Truthful interaction — focus, upstream/downstream reach, exact routes, role comparison, and stories reuse authored nodes and relationships instead of inventing topology or claiming runtime impact.
- Source evidence, only when requested — Evidence-backed Architecture nodes mark themselves SRC n and open Git-verified files and line ranges pinned to one public commit; ordinary artifacts stay source-free.
- Portable by default — the result is one HTML file; exports remain full-diagram and free of temporary viewer state.

Archify is not a general-purpose drawing editor or a Mermaid theme. It turns technical intent into a communication artifact.

</details>
