---
title: "Standalone Explainer Reader Baseline"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/2026-10-23-artifact-reader-baseline/README.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Standalone Explainer Reader Baseline."
relates_to:
  - by-subject/archify/docs/archify-docs-research-2026-10-23-artifact-reader-baseline-readme-2.md
---

# Standalone Explainer Reader Baseline

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/2026-10-23-artifact-reader-baseline/README.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Standalone Explainer Reader Baseline.

This record answers the baseline request on [#1068](https://github.com/tt-a1i/archify/issues/1068): distinguish recorded dev reader behavior from the Version control introduced by #1066 before proposing an implementation slice. It is evidence only. It does not approve, implement, or close any phase of #1068.

The measurements and the three screenshots below are the maintainer-slimmed form of [#1069](https://github.com/tt-a1i/archify/pull/1069) (head 1bc160740efde6f74ec8518c207db049f682325f), captured by [@outlier27-cell](https://github.com/outlier27-cell). They were not recaptured for this copy. [#1069](https://github.com/tt-a1i/archify/pull/1069) can close once this record is on dev.

## Question

What did this recorded Chinese Explainer input do at 390x844 on the two exact revisions below? This record does not decide whether narrow-screen overflow exists in every locale, style, or current-dev scenario.

## Exact inputs and revisions

The same checked-in input was used at both revisions:

```text
archify/examples/delivery.explainer.json
```

| Label | Revision | Version control present |
| --- | --- | --- |
| Recorded dev | b71d1b3e38f71d0f7fe91207b750cc307357c91a | No |
| #1066 head | bd5244388fedd4e74462fb04c588bbbea5c18956 | Yes |

Checked against origin/dev 283734e91458323fe38af3d1a79e770b3be5d6bf, bd524438 is not an ancestor of that dev. The comparison is between two independently rendered revisions, not an assumption that #1066 has already integrated.

## Method

The tracked [capture harness](https://github.com/tt-a1i/archify/blob/HEAD/docs/research/2026-10-23-artifact-reader-baseline/capture-baseline.mjs) renders both revisions and opens them in the repository's ChromeVisualBrowser adapter. It applies identical desktop and narrow viewport metrics, then records layout boxes, control visibility, document overflow, and a PNG screenshot. For the #1066 head only, it substitutes a deterministic response to the existing explicit update-check action so the post-check control label can be measured. This response is installed before navigation; it does not create an initial-load request and it is not part of either rendered page.

A fresh run writes local files that this record does not keep:

- artifacts/dev-b71d1b3.delivery-explainer.html and artifacts/bd524438.delivery-explainer.html
- observations.json (full geometry for every viewport and state)
- desktop screenshots at 1440x900

Those paths are gitignored. The checked-in numbers are the table below and [measurements.json](https://github.com/tt-a1i/archify/blob/HEAD/docs/research/2026-10-23-artifact-reader-baseline/measurements.json). The checked-in screenshots are only the three 390x844 captures that show the narrow overflow and the recorded-dev contrast.

Commands used from the checkout that contains this harness:

```powershell
git fetch origin dev --prune
$devRoot = '<checkout at b71d1b3e38f71d0f7fe91207b750cc307357c91a>'
$referenceRoot = '<checkout at bd5244388fedd4e74462fb04c588bbbea5c18956>'
git -C $devRoot rev-parse HEAD
git -C $referenceRoot rev-parse HEAD
$env:ARCHIFY_DEV_ROOT = $devRoot
$env:ARCHIFY_REFERENCE_ROOT = $referenceRoot
node docs/research/2026-10-23-artifact-reader-baseline/capture-baseline.mjs
```

```bash
git fetch origin dev --prune
dev_root='<checkout at b71d1b3e38f71d0f7fe91207b750cc307357c91a>'
reference_root='<checkout at bd5244388fedd4e74462fb04c588bbbea5c18956>'
git -C "$dev_root" rev-parse HEAD
git -C "$reference_root" rev-parse HEAD
ARCHIFY_DEV_ROOT="$dev_root" ARCHIFY_REFERENCE_ROOT="$reference_root" \
  node docs/research/2026-10-23-artifact-reader-baseline/capture-baseline.mjs
```

## Method (cont. 1)

The harness rejects either root unless its checked-out HEAD exactly equals the SHA in the table above. It deliberately does not render the evidence checkout as dev. Re-running it refreshes the gitignored local outputs. It does not rewrite measurements.json; update that file from the new observations.json only when a new capture replaces this record.

Viewports:

- Desktop: 1440x900
- Narrow: 390x844

States:

- both revisions: initial open;
- bd524438 only: explicit update check yielding a newer stable version.
