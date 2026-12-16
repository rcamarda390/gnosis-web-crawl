---
title: "v2.0.0: 🐙 Closed GitHub Issues (cont. 19)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: 🐙 Closed GitHub Issues (cont. 19)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-19.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-21.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: 🐙 Closed GitHub Issues (cont. 19).

## 🐙 Closed GitHub Issues (cont. 19)

* feat: batch accounting: recordBatchJobLifecycle persists batch state on create and retrieve, accountBatchResults settles costs inline on the /results path under a 30-second bound, StartBatchAccountingSweeper re-drives jobs that timed out with a per-runner ownership identity, EmitBatchAggregateLog writes the aggregate cost entry with the creating request's identity and a bifrost/<version> user agent, calculateBatchAggregateCost reprices Model="mixed" rows per model breakdown during cost recalculation (foreground and background, via the shared persistRecalcOutcomes), and batch_debug is included in list queries; Init takes a batchStore (nil disables batch accounting) (thanks [@SahilChoudhary22](https://github.com/SahilChoudhary22)!)
* feat: input/output/additional cost split persisted on every log and surfaced as cost_breakdown in the log detail API, with cached-read, reasoning, guardrail, MCP and semantic cache detail; fallback billing paths, speech, transcription and OCR usages populate the split, and legacy total-only rows are attributed to input cost
* feat: Bifrost overhead latency: upstream_latency and overhead_latency forwarded from PostLLMHook and backfilled from the root span's authoritative attributes in Inject, stamped only on the terminal entry per trace; computeOverheadBreakdown walks the span tree, computes self-time per span, groups overhead-side spans into buckets (serialization, middleware, plugins, queue wait, key selection, convertor, networking, client delivery, scheduling, worker hand-off, provider-internal) and persists them to overhead_breakdown, with streaming traces folding parse, convert, backpressure, transport CPU and client-write time into their own buckets and using the measured sum as overhead; ConsumesOverheadSpans returns true so the plugin keeps receiving breakdown spans that other connectors no longer see

## 🐙 Closed GitHub Issues (cont. 20)

* feat: service_tier from streamed Anthropic responses flows through convertToProcessedStreamResponse into the log entry so repricing uses the served tier
* feat: video edit requests are logged with their input
* perf: identity and governance context reads are deferred past the non-final-chunk gate in PostLLMHook, and JSON encoding in HTTP helpers uses sonic
* feat: add a no-op HTTPTransportPreAuthHook for the new pre-authentication transport phase
* chore: upgraded core to v1.8.0 and framework to v1.6.0

maxim

1.7.0

* feat: addLatencyTags forwards upstream_latency_ms and overhead_latency_ms as tags on both the generation and the trace, leaving unmeasured values unreported
* fix: sensitive and identity-aware-proxy request headers are redacted in PostLLMHook before export
* feat: add a no-op HTTPTransportPreAuthHook for the new pre-authentication transport phase
* chore: upgraded core to v1.8.0 and framework to v1.6.0

mocker

1.6.0

* feat: add a no-op HTTPTransportPreAuthHook for the new pre-authentication transport phase
* chore: upgraded core to v1.8.0 and framework to v1.6.0

modelcatalogresolver

1.1.0

* chore: upgraded core to v1.8.0 and framework to v1.6.0

otel

1.5.0

* feat: bifrost_overhead_latency_microseconds histogram derived from the root span's overhead attribute, with a microsecond-scale bucket set
* chore: remove the legacy gen_ai.*-namespaced Bifrost-internal attributes, gen_ai.usage.prompt_tokens/completion_tokens and the nanosecond time_to_first_token attribute; buildSpanAttrs and entitySetFromAttrs read the canonical bifrost.* keys and time_to_first_chunk directly
  > [!WARNING]
  >
  > Dashboards and alerts that read the legacy gen_ai.* Bifrost-internal attributes or the nanosecond TTFT attribute must migrate to the bifrost.* keys and time_to_first_chunk (seconds).
* feat: add a no-op HTTPTransportPreAuthHook for the new pre-authentication transport phase
* chore: upgraded core to v1.8.0 and framework to v1.6.0

prompts

1.1.0
