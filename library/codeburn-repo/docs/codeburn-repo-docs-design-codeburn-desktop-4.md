---
title: "CodeBurn Desktop — Design Spec: 10. Risks / open items"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn Desktop — Design Spec: 10. Risks / open items."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-3.md
---

# CodeBurn Desktop — Design Spec

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn Desktop — Design Spec: 10. Risks / open items.

## 10. Risks / open items

- Data-shape drift: hand-kept types between src/ and app/ can diverge (same risk dash/ carries).
  Mitigation: copy menubar types verbatim; T1 emitters ship with typed fixtures the renderer reuses.
- Sankey matrix cost: model×project aggregation may be non-trivial in usage-aggregator.ts; if it slips,
  Spend ships bars+projects first and the Sankey lands in a fast follow.
- Provider-name / project-path privacy: local app shows real project names (unlike shared/sanitized data);
  fine for a local-only window, but keep the sanitize boundary in mind for any future device-pull views.
- Electron version / security defaults: pin Electron, enable contextIsolation, disable nodeIntegration,
  restrict preload surface; no remote content loaded.
