---
title: "BigQuery: Content & Header Capture"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/bigquery.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use BigQuery: Content & Header Capture."
relates_to: ["bifrost-features-observability-bigquery", "bifrost-features-observability-bigquery-5", "bifrost-features-observability-bigquery-7"]
---

# BigQuery

> Source: https://docs.getbifrost.ai/features/observability/bigquery.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use BigQuery: Content & Header Capture.

## Content & Header Capture

The plugin lets you control how much request detail lands in BigQuery:

* **`disable_content_logging`** — Set to `true` to omit conversation content. The `input_history` and `output_message` columns are left empty, while all metadata (tokens, cost, latency, attribution) is still recorded. Use this for privacy-sensitive workloads.

* **`request_headers`** — A list of header-name patterns whose values are captured into the `request_headers` column as a JSON map. Supports exact names (`X-Tenant-ID`) and wildcards (`x-custom-*`, or `*` for all headers).

  <Warning>
    Using `*` captures **all** request headers, including sensitive ones like `Authorization`. Prefer explicit names or scoped wildcards.
  </Warning>

* **`custom_labels`** — Static key-value pairs attached to every row in the `labels` column (JSON). Values support `env.VAR_NAME`, which is handy for environment or region tags.

* **`dimensions`** — Per-request dimensions sent via `x-bf-dim-*` headers are captured automatically into the `dimensions` column (JSON). No configuration required.

***

## Example Queries

Because each trace is a single row, common analytics are plain SQL aggregations. Replace `my-gcp-project.bifrost_traces.traces` with your project, dataset, and table.

**Total cost by team over the last 7 days:**

```sql theme={null}
SELECT
  team_name,
  ROUND(SUM(cost), 4) AS total_cost_usd,
  COUNT(*) AS requests
FROM `my-gcp-project.bifrost_traces.traces`
WHERE DATE(timestamp) >= DATE_SUB(CURRENT_DATE(), INTERVAL 7 DAY)
  AND status = 'success'
GROUP BY team_name
ORDER BY total_cost_usd DESC;
```

**p95 latency by model (today):**

```sql theme={null}
SELECT
  model,
  APPROX_QUANTILES(latency_ms, 100)[OFFSET(95)] AS p95_latency_ms,
  COUNT(*) AS requests
FROM `my-gcp-project.bifrost_traces.traces`
WHERE DATE(timestamp) = CURRENT_DATE()
GROUP BY model
ORDER BY requests DESC;
```

**Error rate by provider (last 24 hours):**

```sql theme={null}
SELECT
  provider,
  COUNTIF(status = 'error') AS errors,
  COUNT(*) AS total,
  ROUND(SAFE_DIVIDE(COUNTIF(status = 'error'), COUNT(*)) * 100, 2) AS error_rate_pct
FROM `my-gcp-project.bifrost_traces.traces`
WHERE timestamp >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 24 HOUR)
GROUP BY provider
ORDER BY error_rate_pct DESC;
```

**Daily token usage trend:**

```sql theme={null}
SELECT
  DATE(timestamp) AS day,
  SUM(prompt_tokens) AS input_tokens,
  SUM(completion_tokens) AS output_tokens,
  SUM(total_tokens) AS total_tokens
FROM `my-gcp-project.bifrost_traces.traces`
WHERE DATE(timestamp) >= DATE_SUB(CURRENT_DATE(), INTERVAL 30 DAY)
GROUP BY day
ORDER BY day;
```

<Tip>
  Always filter on `timestamp` (the partition key) to prune partitions and keep query costs low.
</Tip>

***
