---
title: "Authoring Cookbook: 5. Deliver the trusted artifact"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/authoring-cookbook.md
last_reviewed: 2026-11-25
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use Authoring Cookbook: 5. Deliver the trusted artifact."
relates_to:
  - by-subject/archify/docs/archify-docs-authoring-cookbook.md
---

# Authoring Cookbook

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/authoring-cookbook.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-11-25 · Task: Use Authoring Cookbook: 5. Deliver the trusted artifact.

## 5. Deliver the trusted artifact

render is useful for a quick local output. Use deliver when the file is a handoff, release artifact, or CI output:

```bash
node bin/archify.mjs deliver architecture examples/web-app.architecture.json \
  web-app.html --quality showcase --json
```

deliver freezes the input bytes, renders a same-directory candidate, runs the final artifact checks, and replaces the target only after every gate passes. Its receipt includes specification and artifact SHA-256 hashes. Add --open only for an interactive local handoff:

```bash
node bin/archify.mjs deliver architecture examples/web-app.architecture.json \
  web-app.html --quality showcase --open --json
```

To compare two Architecture snapshots, use compare. It writes the HTML and a sidecar receipt beside it:

```bash
node bin/archify.mjs compare architecture base.json head.json \
  architecture-delta.html --quality showcase --json
```

Repository revision, provider, link mode, or location representation changes are reported separately from component, relationship, and boundary changes. The Delta page never marks a graph entity as changed for provenance alone, and it does not expose repository URLs in the provenance summary.

## 6. Inspect the exact final file

The deterministic checks do not exercise the Viewer in a browser. Collect automated browser evidence from the exact delivered HTML when Chrome or Chromium is available:

```bash
node bin/archify.mjs visual-check web-app.html --json
```

This receipt measures bounded runtime behavior; it does not approve perceptual polish. Inspect the HTML or generated screenshots separately. Follow the [delivery contract](https://github.com/tt-a1i/archify/blob/HEAD/archify/references/delivery-contract.md) when recording supplementary manual browser work; an unconstrained glance supports only perceptual review.

Use the delivery contract for the canonical browser-evidence coverage, artifact binding, visual-review status, and handoff fields. The [Skill contract](https://github.com/tt-a1i/archify/blob/HEAD/archify/SKILL.md) explains the authoring invariants and the bounded repair loop.
