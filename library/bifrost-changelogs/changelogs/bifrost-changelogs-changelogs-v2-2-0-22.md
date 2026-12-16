---
title: "v2.2.0: 🐙 Closed GitHub Issues (cont. 25)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.0: 🐙 Closed GitHub Issues (cont. 25)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-21.md
---

# v2.2.0

> Source: https://docs.getbifrost.ai/changelogs/v2.2.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.0: 🐙 Closed GitHub Issues (cont. 25).

## 🐙 Closed GitHub Issues (cont. 25)

* feat: MCP tool logs record governance entity names beside their IDs, so the plugin stamps user_name, team_name, customer_name, business_unit_name and the multi-valued team, customer and business-unit sets onto the log entry at ingestion instead of leaving the dashboard to render raw UUIDs
* feat: endpoint-attributed MCP inspections carry bounded identity (device, app key, server label, tool name, decision) from the gateway into the MCP authorization path, so an inspected tool call is attributed without trusting payload-supplied headers
* feat: governance errors are classified into the normalized error_type vocabulary, so a 429 raised by a governance rate limit is distinguishable from an upstream 429 on bifrost_error_requests_total
* feat: model allow and block lists accept regex: entries. The *_patterns fields added earlier in this release window were withdrawn in favour of the prefix form, which needs no new schema fields
* fix: UsageTracker.Cleanup() cancels and waits for the periodic reset worker before taking its final budget and rate-limit snapshots. It previously dumped first, so trackerCancel() could cancel an in-flight rate-limit dump and fail with failed to dump rate limits to database: context canceled, and the final dump was not guaranteed to be the tracker's last database writer. A queued ticker event can no longer start another reset cycle during shutdown, the current cycle stops when the tracker context is cancelled, and context.Canceled is treated as an expected result only when that context was actually cancelled [@Constantine3](https://github.com/Constantine3)

jsonparser

1.6.3

* chore: upgraded core to v1.9.0 and framework to v1.7.0

logging

1.8.0

## 🐙 Closed GitHub Issues (cont. 26)

* feat: MCP tool log rows carry governance entity names alongside their IDs, written from the request context at ingestion, so nothing is resolved on read
* feat: endpoint-attributed MCP observations are written onto both the pending and the final MCP tool log entry, with the observation snapshotted so it cannot alias across async entries
* feat: cost recalculation honours time-of-day peak and off-peak pricing, scaling usage-based charges by off_peak_cost_multiplier when a request falls outside every declared peak window
* feat: GA realtime transcription sessions are logged and priced through the standard pipeline with transcription-aware pricing
* fix: a request whose caller disconnected before the upstream finished is logged and finalized deterministically rather than roughly half the time, so abandoned requests no longer leave a log row stuck in its pending state
* docs: clarified that CountRecalcTargets reads a materialized view that can lag, so its Total is an approximation rather than an exact count

maxim

1.7.3

* chore: upgraded core to v1.9.0 and framework to v1.7.0

mocker

1.6.3

* chore: upgraded core to v1.9.0 and framework to v1.7.0

modelcatalogresolver

1.1.3

* chore: upgraded core to v1.9.0 and framework to v1.7.0

otel

1.5.3

* chore: upgraded core to v1.9.0 and framework to v1.7.0

prompts

1.1.3

* chore: upgraded core to v1.9.0 and framework to v1.7.0

routing

1.1.0

* fix: a continuation turn, such as a tool result following a prior user message, is classified instead of skipped when no active session state is found. BuildInputWithDisposition now returns the populated ComplexityInput including LastUserText for trailing-continuation turns in both the chat and responses paths, and computeComplexity falls back to classifying that recovered text, so new or recovered sessions get a tier assignment; the skip path applies only when LastUserText is also empty

semanticcache

1.6.3

* chore: upgraded core to v1.9.0 and framework to v1.7.0

telemetry

## 🐙 Closed GitHub Issues (cont. 27)

1.7.0

* feat: bifrost_error_requests_total carries a normalized error_type label alongside status_code, drawn from a closed prefix-structured vocabulary (caller_*, policy_*, provider_*, bifrost_*, _OTHER), so alarm expressions can separate fault domains with a single regex instead of enumerating status codes
