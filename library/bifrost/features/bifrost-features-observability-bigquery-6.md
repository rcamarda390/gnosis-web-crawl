---
title: "BigQuery: Example Queries"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/bigquery.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use BigQuery: Example Queries."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-bigquery.md
  - by-subject/bifrost/features/bifrost-features-observability-bigquery-5.md
  - by-subject/bifrost/features/bifrost-features-observability-bigquery-7.md
---

# BigQuery

> Source: https://docs.getbifrost.ai/features/observability/bigquery.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use BigQuery: Example Queries.

## Example Queries

Because each trace is a single row, common analytics are plain SQL aggregations. Replace my-gcp-project.bifrost_traces.traces with your project, dataset, and table.

Total cost by team over the last 7 days:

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

p95 latency by model (today):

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

Error rate by provider (last 24 hours):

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

Daily token usage trend:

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

> [!TIP]
>
> Always filter on timestamp (the partition key) to prune partitions and keep query costs low.

## Excluding Columns

Some columns are large and not needed downstream. tools is a common example. List the column names you want left unwritten on every row:

```json theme={null}
{
  "excluded_attributes": ["tools", "raw_request"]
}
```

Because BigQuery writes typed columns, these are column names as they appear in your table (tools), not attribute names (gen_ai.request.tools).

The column stays in the table schema and is simply left unwritten, so existing queries and views keep working. A name that does not match any column is ignored. trace_id and timestamp are required and cannot be excluded. The connector rejects a configuration that names either.

> [!NOTE]
>
> An excluded column is written as NULL, not as an empty string. Filter it with WHERE error_message IS NULL — WHERE error_message = '' will not match.

This is different from Plugin Span Filtering, which chooses which plugin spans contribute to the plugin_pre_latency_ms and plugin_post_latency_ms columns.

## Plugin Span Filtering

By default every plugin's pre- and post-hook execution contributes its latency to the stored row. Use plugin_span_filter inside the BigQuery plugin config to control which plugin spans count toward the flattened latency columns (plugin_pre_latency_ms / plugin_post_latency_ms). It selects whole spans by plugin name. To leave a column empty, see Excluding Columns.

Via config.json (inside the BigQuery plugin config):

```json theme={null}
{
  "plugins": [
    {
      "name": "bigquery",
      "enabled": true,
      "config": {
        "project_id": "my-gcp-project",
        "plugin_span_filter": {
          "mode": "exclude",
          "plugins": ["logging", "compat", "telemetry"]
        }
      }
    }
  ]
}
```

Via the UI: Open the Observability page, select the BigQuery connector, and click Configure Plugin Tracing. Toggle individual plugins on or off and save.

Filter modes:

| Mode | Behaviour |
| - | - |
| exclude | Count all plugins except those listed. |
| include | Count only the listed plugins. |

Plugin names: list each plugin using the exact name shown in the Configure Plugin Tracing sheet. Note that some plugins are registered under a different name than their config key — for example the enterprise prompts and governance plugins appear as enterprise-prompts and enterprise-governance. Common names include telemetry, logging, otel, semantic_cache, compat, maxim, enterprise-prompts, enterprise-governance, datadog, bigquery, and guardrails.
