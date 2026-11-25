---
title: "Observability — proxy metrics: Cardinality discipline (cont. 1)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/observability.md
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Observability — proxy metrics: Cardinality discipline (cont. 1)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-observability.md
  - by-subject/headroom/docs/headroom-docs-observability-3.md
---

# Observability — proxy metrics

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/observability.md · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Observability — proxy metrics: Cardinality discipline (cont. 1).

## Cardinality discipline (cont. 1)

- model / region: read from path params + Config::bedrock_region.
- auth_mode: 3-variant enum (payg, oauth, subscription).
- provider: 3 values (anthropic, openai_chat, openai_responses).
- strategy: &'static str from the compressor's BlockAction::Compressed.
- content_type: &'static str from headroom_core::transforms::ContentType.
- tier: validated through
  crate::observability::metric_names::service_tier::validate(raw: &str).
  Returns one of {auto, default, flex, on_demand, priority, scale}
  or the sentinel "other" for anything else. The raw inbound
  value is never used as a label. A malicious client posting
  {"service_tier":"<random>"} per request gets bucketed to
  "other" and a tracing::warn! is emitted so wire-format drift
  surfaces loudly in logs.
- status: 5-variant enum.
- tool (Python-side wrap_rtk_invocations_total): bounded by the
  set of tools the wrap CLI rewrites, captured by
  headroom.cli.wrap_rtk_metrics.
- model (Python-side requests_by_model /
  _cache_requests_by_model): unlike the Rust path above, the Python
  proxy reads model from the request body, so it is client-supplied.
  It is bounded at record time by MAX_DISTINCT_MODELS
  (headroom.telemetry.context): once the cap is reached, further
  distinct models bucket into the "other" sentinel and a one-time
  warning is logged, mirroring the tier discipline above. A name
  containing control characters or longer than 128 characters never
  becomes a key at all: it buckets straight into "other". Such writes
  are also excluded from the per-model cache-bust attribution, so a junk
  write cannot make a later genuine "other" model's first write look
  like a bust. Cache-bust attribution keys on the caller's model value
  rather than the display string, so a numeric model (123) and its string
  form ("123") keep separate histories. Cache history is bounded
  independently of the display map: once it holds MAX_DISTINCT_MODELS
  entries, further new model values attribute to "other", so the

## Cardinality discipline (cont. 2)

  history can never exceed the cap plus "other" either. The
  in-memory dicts and the exported headroom_requests_by_model series
  can never exceed the cap plus "other".

Every label vocabulary listed above is bounded by code, so no
client-supplied value can drive label cardinality unbounded.

There is no code path where a malicious client can drive label
cardinality unbounded.

## See also

- crates/headroom-proxy/src/observability/ — implementation.
- REALIGNMENT/09-phase-G-rtk-observability.md — spec.
- REALIGNMENT/10-phase-H-python-retirement.md — H1 acceptance gate.
