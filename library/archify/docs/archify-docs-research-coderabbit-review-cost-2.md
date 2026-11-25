---
title: "CodeRabbit review cost and latency controls: Documented controls and limits (cont. 1)"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/coderabbit-review-cost.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use CodeRabbit review cost and latency controls: Documented controls and limits (cont. 1)."
relates_to:
  - by-subject/archify/docs/archify-docs-research-coderabbit-review-cost.md
  - by-subject/archify/docs/archify-docs-research-coderabbit-review-cost-3.md
---

# CodeRabbit review cost and latency controls

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/coderabbit-review-cost.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use CodeRabbit review cost and latency controls: Documented controls and limits (cont. 1).

## Documented controls and limits (cont. 1)

| Control | Documented mechanism | Performance and coverage implication |
| --- | --- | --- |
| Manual pause/trigger | PR comments @coderabbitai pause and resume stop/restart automatic review. review is incremental; full review reviews the whole PR from scratch. @coderabbitai ignore belongs in the PR description. | Batch ready changes before another pass. Pause is documented as stopping automatic reviews; it is not a documented cancellation API for an already-running review. [Review commands](https://docs.coderabbit.ai/reference/review-commands) |
| Cache | disable_cache defaults to false; setting true refetches code/dependencies each run. The FAQ explicitly connects encrypted code/dependency caching with faster reviews. | Keep the default. No per-repository speedup magnitude is documented. [Configuration reference](https://docs.coderabbit.ai/reference/configuration), [FAQ](https://docs.coderabbit.ai/faq) |
| Profile and summaries | Current profiles are quiet/chill/assertive; chill is default. Quiet groups some feedback into the summary. Summary, changed-file summary and sequence-diagram switches govern generated content; a summary placeholder still triggers generation with high_level_summary: false. | No documented latency guarantee. Profiles also change tool strictness where fallback configuration is used. Fewer visible comments do not prove less analysis. [Configuration reference](https://docs.coderabbit.ai/reference/configuration), [Tool behavior](https://docs.coderabbit.ai/tools) |
| Pre-merge checks | Built-in/custom checks perform separate agentic validations; off disables a check and warning/error change enforcement. Docstrings can return indeterminate when eligible files cannot be analyzed. | Turning these off removes evidence. The vendor's “faster reviews” claim concerns earlier feedback to humans, not measured bot runtime reduction. [Built-in checks](https://docs.coderabbit.ai/pr-reviews/pre-merge-checks) |

## Documented controls and limits (cont. 2)

| Control | Documented mechanism | Performance and coverage implication |
| --- | --- | --- |
| Queue/timing | No user-set debounce interval, scheduling delay, queue priority, concurrency cap or review-runtime timeout was found in the reviewed public reference/commands. Rate-limit availability is provider-controlled; the FAQ says rapid pushes can supersede reviews while still consuming allowance. | Scope and trigger controls are available; provider queue time remains a confounder. Absence here is a documentation finding, not proof that no private capability exists. [Configuration reference](https://docs.coderabbit.ai/reference/configuration), [Review commands](https://docs.coderabbit.ai/reference/review-commands), [FAQ](https://docs.coderabbit.ai/faq) |

Tools run in sandboxes and are chosen based on repository files. Losing an excluded output can change what tools can inspect or what an invoked command can load. A golden comparison can protect exact reproduction from retained inputs, but cannot replace independent review of those inputs or inspect a deployed artifact's behavior. [Third-party tools](https://docs.coderabbit.ai/tools)
