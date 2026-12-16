---
title: "v2.2.1: 🐙 Closed GitHub Issues (cont. 27)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.1: 🐙 Closed GitHub Issues (cont. 27)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1-16.md
---

# v2.2.1

> Source: https://docs.getbifrost.ai/changelogs/v2.2.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.1: 🐙 Closed GitHub Issues (cont. 27).

## 🐙 Closed GitHub Issues (cont. 27)

* chore: upgraded core to v1.9.1 and framework to v1.7.1
* feat: MCP tool log rows carry governance entity names alongside their IDs, written from the request context at ingestion, so nothing is resolved on read
* feat: endpoint-attributed MCP observations are written onto both the pending and the final MCP tool log entry, with the observation snapshotted so it cannot alias across async entries
* feat: cost recalculation honours time-of-day peak and off-peak pricing, scaling usage-based charges by off_peak_cost_multiplier when a request falls outside every declared peak window
* feat: GA realtime transcription sessions are logged and priced through the standard pipeline with transcription-aware pricing
* fix: a request whose caller disconnected before the upstream finished is logged and finalized deterministically rather than roughly half the time, so abandoned requests no longer leave a log row stuck in its pending state
* docs: clarified that CountRecalcTargets reads a materialized view that can lag, so its Total is an approximation rather than an exact count

maxim

1.7.4

* chore: upgraded core to v1.9.1 and framework to v1.7.1

mocker

1.6.4

* chore: upgraded core to v1.9.1 and framework to v1.7.1

modelcatalogresolver

1.1.4

* chore: upgraded core to v1.9.1 and framework to v1.7.1

otel

1.5.4

* chore: upgraded core to v1.9.1 and framework to v1.7.1

prompts

1.1.4

* chore: upgraded core to v1.9.1 and framework to v1.7.1

routing

1.1.1

## 🐙 Closed GitHub Issues (cont. 28)

* chore: upgraded core to v1.9.1 and framework to v1.7.1
* fix: a continuation turn, such as a tool result following a prior user message, is classified instead of skipped when no active session state is found. BuildInputWithDisposition now returns the populated ComplexityInput including LastUserText for trailing-continuation turns in both the chat and responses paths, and computeComplexity falls back to classifying that recovered text, so new or recovered sessions get a tier assignment; the skip path applies only when LastUserText is also empty

semanticcache

1.6.4

* chore: upgraded core to v1.9.1 and framework to v1.7.1

telemetry

1.8.0

* feat: metrics export includes user id and user name labels, so per-user attribution is available in Prometheus
* chore: upgraded core to v1.9.1 and framework to v1.7.1
* feat: bifrost_error_requests_total carries a normalized error_type label alongside status_code, drawn from a closed prefix-structured vocabulary (caller_*, policy_*, provider_*, bifrost_*, _OTHER), so alarm expressions can separate fault domains with a single regex instead of enumerating status codes
