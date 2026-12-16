---
title: "v2.0.0"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-2.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0.

> v2.0.0 changelog - 2026-08-26

> [tab] NPX
>
> ```bash theme={null}
> npx -y @maximhq/bifrost --transport-version v2.0.0
> ```

> [tab] Docker
>
> ```bash theme={null}
> docker pull maximhq/bifrost:v2.0.0
> docker run -p 8080:8080 maximhq/bifrost:v2.0.0
> ```

Bifrost(HTTP)

2.0.0

> [!NOTE]
>
> v2.0.0 is the first stable release on the 2.0 line. This changelog rolls up 2.0.0-prerelease1 (based on [v1.6.3](https://docs.getbifrost.ai/changelogs/v1.6.3.md)), 2.0.0-prerelease2, 2.0.0-prerelease3 and the final release window, so it is the complete delta for a deployment upgrading from any v1.6.x release. Fixes that also shipped on the v1.6.x line after v1.6.3 are listed once here.

> [!WARNING]
>
> Breaking changes. Read the [v2.0.0 migration guide](by-subject/bifrost/migration-guides/bifrost-migration-guides-v2-0-0.md) before upgrading. This includes migrating dashboards, alerts, and queries from removed legacy observability attribute aliases to their canonical bifrost.* or OpenTelemetry semantic-convention keys.

## ⚠️ Known Limitations

* Runware Video API costing - Runware video jobs complete asynchronously, and the provider-reported inference cost becomes available only on a later retrieve response. v2.0.0 does not attribute that cost back to the original generation log, while retrieve polls are intentionally non-billable to avoid charging the same job more than once. As a result, Runware Video API operations are logged without their inference cost even though a completed retrieve response can contain usage.cost.total_cost.

## ✨ Features

* Batch Accounting - Provider batch jobs are tracked in a new batch_jobs table and settled asynchronously: results are priced per model from catalog batch rates (0.5 default ratio) on the /results path, one aggregate cost log is written idempotently with the creating request's identity, a background sweeper with ownership fencing re-drives jobs that timed out, settled usage is charged exactly once to the creating user's budgets and rate limits (including unscoped virtual key budgets on model-less batch-create requests), mixed-model batch rows are repriced during cost recalculation, and the log detail view shows a Batch Details block with per-state request counts and the settled cost
* Claude-on-Vertex Batches - Vertex batch jobs route Anthropic models to publishers/anthropic/..., build Claude-on-Vertex JSONL instances, round-trip custom_id, and preserve tools, toolConfig, cachedContent, labels and display_name on Gemini/Vertex batch requests
* Input / Output Cost Split - Every log carries input_cost, output_cost and additional_cost (guardrails, semantic cache, MCP) next to the total, across the RDB, ClickHouse, matviews, recalculation and the quota API; speech, transcription and OCR usages carry BifrostCost; the log detail view shows the split with per-category detail
