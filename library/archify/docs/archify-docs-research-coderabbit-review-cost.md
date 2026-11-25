---
title: "CodeRabbit review cost and latency controls"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/coderabbit-review-cost.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use CodeRabbit review cost and latency controls."
relates_to:
  - by-subject/archify/docs/archify-docs-research-coderabbit-review-cost-2.md
---

# CodeRabbit review cost and latency controls

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/coderabbit-review-cost.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use CodeRabbit review cost and latency controls.

Checked official documentation on 2026-10-10. This note separates documented mechanisms from hypotheses; no configuration, review command, or external setting was changed by this research.

## Practical finding

The narrow candidate is to exclude only the 30 checked-in HTML copies corresponding to the 15 golden outputs, while retaining their generators, runtime template, schema, authored JSON, and other HTML. This reduces duplicate review input, but any latency benefit remains unmeasured. Filtering also changes checkout and coverage; successful generated-output CI establishes freshness, not visual quality or CodeRabbit review of the excluded files.

## Documented controls and limits

| Control | Documented mechanism | Performance and coverage implication |
| --- | --- | --- |
| reviews.path_filters | Review include/exclude patterns also affect Git sparse checkout. | Less input is plausible; excluded files may also be absent from tool context. [Configuration reference](https://docs.coderabbit.ai/reference/configuration) |
| Generated-file handling | Defaults ignore generated directories/suffixes, build output, lock files, archives and minified assets; they do not blanket-ignore HTML. Exclusions win regardless of order; ordinary positive includes restrict scope. Review globs and sparse-checkout matching differ. Excluded files disappear from walkthrough/Change Stack, though GitHub retains its full file list. | Use exact negative paths alone for these copies. A source retained by review matching does not establish the exact sandbox inventory. The vendor describes filtering as faster, without a quantitative promise. [Path controls and ignored paths](https://docs.coderabbit.ai/configuration/path-instructions) |
| Incremental review | auto_incremental_review: true is the default: each eligible push reviews new commits since the previous review. false leaves subsequent pushes for manual review. Drafts default to skipped. auto_pause_after_reviewed_commits defaults to 5; 0 disables the pause, and the counter resets when lifted. | Reduce redundant triggers during rapid iteration. This controls review frequency, not the duration of one review. Label opt-in with automatic reviews disabled still permits later incremental reviews while the label remains. [Automatic review controls](https://docs.coderabbit.ai/configuration/auto-review) |
