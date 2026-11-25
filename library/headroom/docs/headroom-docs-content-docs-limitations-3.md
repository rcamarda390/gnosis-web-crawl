---
title: "Limitations: Configuration Tuning"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/limitations.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Limitations: Configuration Tuning."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-limitations.md
  - by-subject/headroom/docs/headroom-docs-content-docs-limitations-2.md
---

# Limitations

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/limitations.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Limitations: Configuration Tuning.

## Configuration Tuning

| Parameter | Default | Effect |
|---|---|---|
| min_items_to_analyze | 5 | Arrays below this pass through |
| min_tokens_to_crush | 200 | Content below this passes through |
| max_items_after_crush | 15 | Upper bound on retained items |
| variance_threshold | 2.0 | Std devs for anomaly detection (lower = more preserved) |
| protect_analysis_context | True | Protect code when user asks about it |
| protect_recent_code | 4 | Messages from end to protect code in |
| skip_user_messages | True | Never compress user messages |
| toin_confidence_threshold | 0.3 | Minimum TOIN confidence to apply hints |

## Provider Interactions

- CacheAligner maximizes Anthropic/OpenAI prefix cache hit rates
- Token counting uses model-specific tokenizers (tiktoken for OpenAI, calibrated estimation for Anthropic)
- Compression works with all providers -- no provider-specific limitations
- Compressed content is valid JSON -- downstream tools and parsers work unchanged

## TOIN Cold Start

The Tool Output Intelligence Network (TOIN) learns compression patterns from usage. For new tool types:

- No learned patterns exist -- falls back to statistical heuristics
- Confidence below toin_confidence_threshold (default 0.3) -- TOIN hints ignored
- Patterns build up over time as tools are used repeatedly
- Cross-session learning requires persistence (TelemetryConfig.storage_path)

## Telemetry and the Upload Beacon

Headroom ships two independent, separately-defaulted switches
(headroom/telemetry/beacon.py:1-92) -- worth knowing about before you treat
this page's "nothing leaves the machine" framing as universal:

- HEADROOM_TELEMETRY -- off by default, opt-in. Aggregates compression
  stats locally for the in-process collector and the /stats endpoint.
  Never leaves the machine.
- HEADROOM_BEACON -- on by default, opt-out. Uploads an anonymous
  summary of how compression behaved, so we can see when a release regresses a
  ratio or starts skipping a content type across real workloads instead of only
  our own test corpus. It carries counters and identifiers only: token totals,
  compression ratios, skip reasons, provider and model ids, failure counts, plus
  OS and architecture. Never prompts, completions, code, or file paths -- the
  collector allowlists fields server-side and drops the rest. Disable it with
  HEADROOM_BEACON=off, HEADROOM_TELEMETRY=off, the cross-tool DO_NOT_TRACK=1 convention, or by
  running offline. is_beacon_enabled() is fail-open: an unrecognized value
  uploads rather than staying silent. See [Proxy](https://github.com/docs/proxy) for the full
  field list.

These are deliberately separate so that enabling local /stats does not
silently start an upload on the next release. The one crossing only ever turns
the upload off: an explicit HEADROOM_TELEMETRY=off also stops the beacon
(unless HEADROOM_BEACON=on).
