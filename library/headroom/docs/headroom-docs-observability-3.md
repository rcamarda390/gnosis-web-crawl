---
title: "Observability — proxy metrics: H4 prometheus crate version pin"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/observability.md
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Observability — proxy metrics: H4 prometheus crate version pin."
relates_to:
  - by-subject/headroom/docs/headroom-docs-observability.md
  - by-subject/headroom/docs/headroom-docs-observability-2.md
  - by-subject/headroom/docs/headroom-docs-observability-4.md
---

# Observability — proxy metrics

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/observability.md · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Observability — proxy metrics: H4 prometheus crate version pin.

## H4 prometheus crate version pin

The H3 contract above relies on the prometheus crate's v0.13
gather() semantics — empty MetricVec families are omitted from
the scrape. This is implementation-defined behaviour. If
crates/headroom-proxy/Cargo.toml ever bumps the prometheus
dependency, retest the alarm contract:

1. Start a fresh proxy.
2. curl /metrics and confirm every counter / gauge family has
   HELP/TYPE + an __init__ row.
3. Confirm histograms (*_cache_hit_rate_per_session,
   *_compression_ratio_by_strategy) DO NOT appear (no
   observe() calls yet).
4. Drive one cache-hit session, scrape again, confirm histograms
   now appear.
5. Confirm passthrough_bytes_modified_total stays at 0 across
   passthrough requests.

The crate version is pinned exactly (= "0.13.4", no caret) in
Cargo.toml precisely so a silent semver bump cannot break the
contract without a code-review trigger.

## C2 alarm wiring

proxy_passthrough_bytes_modified_total fires from proxy.rs when
a dispatcher arm that promised byte-equal passthrough
(Outcome::NoCompression or Outcome::Passthrough) produces a
final body of a different byte length. The check runs BEFORE the
PR-E4 prompt_cache_key injector so the injector's intentional byte
mutations do not trip the alarm.

## H1 per-strategy ratio wiring

proxy_compression_ratio_by_strategy samples one observation per
strategy using the strategy's OWN before/after token counts
(plumbed through Outcome::Compressed.per_strategy_tokens from
the manifest in live_zone_anthropic / live_zone_openai /
live_zone_responses). Pre-H1 the same aggregate ratio was
emitted per strategy when multiple strategies ran on one body,
making Phase H per-strategy dashboards read garbage.

## H2 aborted-stream gate

The proxy_cache_hit_rate_per_session histogram observes ONLY
when the SSE stream completed:

* Anthropic: state.status == StreamStatus::MessageStop after the
  channel closes.
* OpenAI Chat: state.usage.is_some() (the final usage chunk only
  arrives at stream completion).
* OpenAI Responses: state.terminal_status().is_some().

A client disconnect mid-stream closes the channel without setting
the terminal flag — under H2 we log + skip rather than observe a
garbage half-stream sample.

## Cardinality discipline

Every label vocabulary is bounded by code, not customer input:
