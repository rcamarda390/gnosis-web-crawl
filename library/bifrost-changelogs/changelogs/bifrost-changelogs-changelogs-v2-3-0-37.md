---
title: "v2.3.0: 🐙 Closed GitHub Issues (cont. 20)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐙 Closed GitHub Issues (cont. 20)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-36.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐙 Closed GitHub Issues (cont. 20).

## 🐙 Closed GitHub Issues (cont. 20)

* feat: implement HTTPTransportResponseHeadersHook as a no-op that leaves response headers unchanged
* chore: upgraded core to v1.12.0 and framework to v1.9.0

modelcatalogresolver

1.1.10

* fix: mark resolver-generated fallbacks as inferred so caller-fault errors are not retried on providers the caller never named
* chore: upgraded core to v1.12.0 and framework to v1.9.0

otel

1.6.0

* feat: export A2A client spans and the a2a.client.operation.duration metric
* feat: add export\_raw\_payloads profile option
* feat: add excluded\_attributes profile option
* feat: export bifrost.cost.\* breakdown attributes
* feat: read the typed LLM span payload
* feat: OTLP exporters dial through the global API proxy
* feat: strip exported content for virtual keys that turn content logging off
* feat: implement HTTPTransportResponseHeadersHook as a no-op
* fix: report effective status and add error\_type to bifrost\_error\_requests\_total
* fix: honour the https scheme on OTLP HTTP metrics endpoints
* fix: rename the per-replica datapoint label to bifrost\_instance\_id
* chore: upgraded core to v1.12.0 and framework to v1.9.0

prompts

1.1.10

* feat: implement HTTPTransportResponseHeadersHook as a no-op that leaves response headers unchanged
* chore: upgraded core to v1.12.0 and framework to v1.9.0

routing

1.2.0

* feat: decision-model complexity classifier (TypeSafe Jev, Laya, Nimble, Clef and OpenAI decision models) as primary or semantic fallback, with per-tier guidance and decision cost tracking
* feat: send complexity classification decisions in the list shape
* feat: ttft\_timeout\_ms sets the first-token deadline for streaming attempts
* fix: LLM fallback classifier no longer sends temperature 0
* chore: read embedding input through the new item shape
* chore: upgraded core to v1.12.0 and framework to v1.9.0

semanticcache

1.7.0

## 🐙 Closed GitHub Issues (cont. 21)

* feat: scope cache entries by virtual key and user, with a disable\_identity\_scoping opt-out
* feat: cache\_tool\_call\_responses (default false) skips caching responses that carry client-executed tool calls, shell\_call and apply\_patch\_call included
* feat: record lookup outcome for x-bifrost-cache-\* response headers, including streams
* feat: implement HTTPTransportResponseHeadersHook as a no-op
* fix: isolate cache entries by request family (thanks [@Atharva-Kanherkar](https://github.com/Atharva-Kanherkar)!)
* fix: snapshot the response before PostLLMHook returns so async cache writes do not race core cleanup
* fix: placeholder vector on embedding failure and stricter config validation
* fix: include embedding task params in the cache hash
* chore: build cache keys from the new embedding input shape and the new oauth\_key\_config key schema
* chore: upgraded core to v1.12.0 and framework to v1.9.0

telemetry

1.9.0

* feat: add app label to request-level metrics
* feat: derive metric labels from the enrichment dimension registry
* feat: key health and rotation metrics follow the new failure classes, including timeout and cancelled
* feat: implement HTTPTransportResponseHeadersHook as a no-op
* fix: label error metrics with the effective HTTP status instead of unknown
* fix: apply plugin custom\_labels and resolve the plugin per request after reloads
* fix: record billed usage from cancelled and failed requests
* fix: build each metric's label set in a fresh slice so custom labels do not alias
* chore: upgraded core to v1.12.0 and framework to v1.9.0
