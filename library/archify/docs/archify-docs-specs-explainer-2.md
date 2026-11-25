---
title: "Explainer: a concise visual answer: Reading"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/specs/explainer.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Explainer: a concise visual answer: Reading."
relates_to:
  - by-subject/archify/docs/archify-docs-specs-explainer.md
---

# Explainer: a concise visual answer

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/specs/explainer.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Explainer: a concise visual answer: Reading.

## Reading

- A node label named in a panel's text links both ways with the node: hovering either lights the other. Hovering anywhere in a linked step lights its part of the diagram.
- Step lists that point into a diagram, sequence diagrams and otherwise unwalked workflows can be walked one step, message or node at a time; the walk bar replaces its start button.
- Clicking a preview node, or the diagram's "open interactive view" control, opens the native Viewer focused on that node. The Viewer follows the page theme, and editorial pages open it in its editorial preset.
- Hovering a citation, or a node tied to a source, shows a source card: the kind of source, its location, the pinned excerpt or note, the commit and the link.
- Each panel, and any selected text, can produce a follow-up question that names the page, panel and ID, for the agent to revise only that panel.
- Export saves the page as a 2× PNG, WebP or JPG long image, or prints it to PDF; controls, dialogs and walk bars are left out.

## References

[text](source:id) becomes normal text plus <sup class="cite"><a href="#source-id">n</a></sup>. Empty labels are allowed. Number sources by their first appearance in reading order, then append unused sources in declaration order. Repeated references keep their number. Source items contain only title, link or repository location.

Native diagram links retain real node, route and edge checks. Linked steps open the full Viewer already focused on the intended targets. Static SVG remains available for reading and printing. The page carries each Viewer compressed and inflates it on first open.

## Runtime and cost

finalize explainer runs validate, atomic deliver and check. Explainer delivery and acceptance require these three static gates; browser acceptance is outside this workflow. Compact and full receipts record the browser gate as not requested and not run. Native diagram types retain their prior behavior.

Code excerpts still read a pinned commit and actual file lines. Contained images and native HTML are frozen into the delivery. Check validates source/asset hashes, document references and native geometry; this protects the artifact contract rather than rating its conclusions.

Writing checks advise “把限定条件写进 scope 或来源” for qualifier wording in summary, reasons and body. Scope and sources are excluded. Unsupported author syntax fails with a line, component, reason and repair example.

## Examples and acceptance

- [Comparison](by-subject/archify/docs/archify-docs-specs-explainer-examples-comparison.md): modular monolith or microservices.
- [Mechanism](by-subject/archify/docs/archify-docs-specs-explainer-examples-mechanism.md): cache miss without a diagram.
- [Diagram](by-subject/archify/docs/archify-docs-specs-explainer-examples-diagram.md): cache miss with a native sequence and linked steps.

Build with node docs/specs/explainer/prototypes/build.mjs /tmp/explainer-board. No installation is required.

Required regression coverage: summary/reasons/scope parsing and bounds; first-panel placement; 12-column row sums and fixed spans; first-use citations and empty labels; qualifier exclusions; fast finalize receipts; unchanged native finalize; Git excerpt safety; data-chart reading and diagnostics; patch, packaged runtime, no-JavaScript, print and native target navigation; side-by-side steps and their wrap; walk-throughs, text-to-node links, follow-up questions, style menu and long-image export.

Run node --test test/explainer-*.test.mjs and npm test; browser coverage runs with ARCHIFY_EXPLAINER_BROWSER_TESTS=1 node --test test/explainer-browser.test.mjs. Measure all three fast finalizations. Tests confirm behavior; visual tuning remains a separate task.
