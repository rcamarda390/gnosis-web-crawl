---
title: "Label clearance without rejecting existing diagrams: Workflow overlap"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/reviews/issue-199/README.md
last_reviewed: 2026-10-06
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use Label clearance without rejecting existing diagrams: Workflow overlap."
relates_to: ["archify-docs-reviews-issue-199-readme"]
---

# Label clearance without rejecting existing diagrams

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/reviews/issue-199/README.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-10-06 · Task: Use Label clearance without rejecting existing diagrams: Workflow overlap.

## Workflow overlap

Same input and viewport, before and after. The `PromptScript` label keeps its
font size and node bounds while moving below the icon.

| Base | Candidate |
| --- | --- |
| ![Workflow before](base--workflow-v1.png) | ![Workflow after](candidate--workflow-v1.png) |

## Long stage title

The title wraps inside the existing stage frame without rejecting the input.

| Base | Candidate |
| --- | --- |
| ![Stage title before](base--stage-long.png) | ![Stage title after](candidate--stage-long.png) |

## Attribution

- Souptik Chakraborty (`Souptik96`, #220): semantic icon footprint and selective
  label-clearance approach; adapted here to preserve narrow-input acceptance
  and cover workflow.
- `276970789` (#257): measuring the complete ordinal-prefixed stage title and
  fitting it to the frame; extended here with non-rejecting wrapping.
- `mekhovov` (#425): the existing sequence header fix is preserved in dev and
  remains attributed through its original commit history.

The integration commit credits the two adapted contributions with
`Co-authored-by` trailers. The overlapping PRs are not automatically closed.

## Bounded performance check

After the full suite finished, public CLI `deliver` ran seven alternating
base/candidate pairs per input on the same machine (Node 22.23.2). The first
pair was discarded as warm-up; these are medians of six samples per version.

| Input | Base | Candidate | Change |
| --- | ---: | ---: | ---: |
| narrow-valid | 331.19 ms | 331.57 ms | +0.11% |
| stage-long | 360.24 ms | 359.96 ms | -0.08% |
| workflow-v2 | 398.99 ms | 390.94 ms | -2.02% |

No material slowdown was observed in these small matched samples. This measures
local rendering/validation/delivery, not agent authoring, browser interaction,
or a general performance guarantee. No speedup is claimed.

Canonical ZIP note: the local Homebrew Node 22.23.2 links zlib 1.2.12, while
the official Node 22.23.2 runtime uses zlib 1.3.1-e00f703. The first CI ZIP
byte comparison exposed that difference. The final archive was rebuilt with
the SHA-256-verified official runtime; all 84 uncompressed entries are identical
to the already-tested archive. This follow-up changes compression bytes only.
