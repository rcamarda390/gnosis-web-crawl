---
title: "Agent Orchestration"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/agent-orchestration.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Agent Orchestration."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-agent-orchestration-2.md
---

# Agent Orchestration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/agent-orchestration.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use Agent Orchestration.

Repeated agent wakes usually rebuild the same expensive prompt shape. The useful split is simple: keep the byte-stable prefix first, keep the volatile wake-specific digest later, and keep run-specific context at the end so the repeated prefix stays cacheable.

## Repeated wake anatomy

Each wake tends to carry four different layers:

- stable instructions, project rules, and tool contracts
- the current task and other instruction-bearing fields
- the volatile per-wake memory digest
- recent loop state, tool output, and child-agent context

The stable layers should stay byte-identical across wakes. The volatile layers should move to the live zone, where they can change without invalidating the cacheable prefix.

## CacheAligner is detector-only

CacheAligner does not rewrite messages. It inspects the prefix, emits warnings for volatile content, and records observability data so callers can fix their own assembly logic.

The detector reports:

| Field | What it tells you |
|---|---|
| warnings | Which parts of the prefix look unstable |
| cache_metrics.stable_prefix_bytes | Size of the stable prefix in bytes |
| cache_metrics.stable_prefix_tokens_est | Estimated token size of the stable prefix |
| cache_metrics.stable_prefix_hash | Hash of the stable prefix for repeated-wake comparison |
| cache_metrics.prefix_changed | Whether the stable prefix drifted since the last wake |
| cache_metrics.previous_hash | Hash from the previous wake, when available |
| markers | The emitted stable_prefix_hash marker for downstream observability |

If CacheAligner warns about drift, keep the prefix stable in the caller. The transform is a detector, not a repair pass.

## Stable prefix layout

Put the byte-stable prefix first, then the live wake digest, then any run-specific context.

That layout keeps the provider cache path predictable:

1. Stable instructions stay identical.
2. The wake digest changes without disturbing the cacheable prefix.
3. Recent tool output and child-agent context stay outside the repeatable prefix.

## Real wake measurements

Use the issue comment guidance when measuring real wakes:

| Field | Record |
|---|---|
| Prompt section id | Name the section that changed or repeated |
| Byte/token estimate | Capture the section size before and after curation |
| Digest version | Track which digest schema was used |
| Cache-hit expectation | Note whether the section should stay cacheable |
| Compressed size | Record the compacted payload size |
| Section type | Mark the section as instruction-bearing or safe to compress |

That checklist helps separate the repeated prefix from the volatile digest before you decide where CCR belongs.

## CCR digest curation

CCR keeps compression reversible. The compressed digest can stay compact while the original backing detail remains recoverable from the local store.

The pieces that matter here are:

- headroom_retrieve for on-demand recovery of stored originals
- HEADROOM_CCR_TTL_SECONDS for sizing the local store lifetime
- compression_strategy as the authoritative discriminator on stored CCR entries

For routing decisions, the same rule in plain terms is: headroom_retrieve recovers originals, HEADROOM_CCR_TTL_SECONDS sizes the local lifetime, compression_strategy identifies the producing path, and shape inference is not the routing authority.

When a stored original expires, regenerate the digest or re-read the source content. Do not infer routing from payload shape. Use the stored compression_strategy metadata to understand how the original was produced.
