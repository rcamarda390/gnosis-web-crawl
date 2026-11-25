---
title: "BigQuery: Plugin Span Filtering (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/bigquery.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use BigQuery: Plugin Span Filtering (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-bigquery.md
  - by-subject/bifrost/features/bifrost-features-observability-bigquery-6.md
  - by-subject/bifrost/features/bifrost-features-observability-bigquery-8.md
---

# BigQuery

> Source: https://docs.getbifrost.ai/features/observability/bigquery.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use BigQuery: Plugin Span Filtering (cont. 1).

## Plugin Span Filtering (cont. 1)

> [!NOTE]
>
> Unlike the OTEL and Datadog connectors, BigQuery has no span tree — a filtered plugin span's latency is simply omitted from the flattened row, and no re-parenting occurs. Each observability connector has its own independent plugin_span_filter. It follows the standard plugin config precedence rules; to make a config.json value override UI-saved DB settings on restart, set source_of_truth: "config.json". See [Source of Truth & Reconciliation](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md) for details.

## Agent Gateway

A2A traces use the same table and writer as LLM traces. Each completed trace becomes a row, with the A2A operation name in request_type and the following additional nullable STRING columns:

| Column | A2A value |
| - | - |
| agent_name | Registered agent name. |
| a2a_task_id | Task ID, when available. |
| a2a_task_state | Final observed task state. |
| conversation_id | A2A context ID, when available. |

Existing columns hold trace_id, request_id, session_id, status, errors, latency, and governance attribution. stream identifies streaming and subscription operations. Structured request content goes into input_history; response content, including returned tasks, artifacts, and accumulated streaming output, goes into output_message. A streaming operation produces a completed row rather than one row per stream event.

disable_content_logging and virtual-key or project content suppression omit message content. excluded_attributes can exclude columns from the row. Raw HTTP payloads require Agent Gateway raw capture plus export_raw_payloads; gRPC has structured content but no raw HTTP capture.

With create_table_if_not_exists enabled, startup appends missing columns to an existing table while preserving its rows. For manually managed tables, add these four nullable columns before enabling the updated connector. The UI's View table schema dialog provides the full current schema.

```sql theme={null}
SELECT timestamp, request_type, agent_name, a2a_task_id,
       a2a_task_state, conversation_id, status, latency_ms,
       input_history, output_message
FROM `my-gcp-project.bifrost_traces.traces`
WHERE timestamp >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 1 HOUR)
  AND agent_name IS NOT NULL
ORDER BY timestamp DESC;
```

See [Agent Gateway observability](https://docs.getbifrost.ai/features/agent-gateway/observability.md#export-to-observability-connectors) for operation coverage and correlation.

## Troubleshooting

### Table or dataset not found

Symptom: Errors about a missing dataset or table on startup.
Cause: create_table_if_not_exists is false and the table does not exist, or the service account lacks create permissions.
Fix: Either enable auto-creation, or run the CREATE TABLE statement manually and grant the service account roles/bigquery.dataEditor.

### Authentication failures

Symptom: failed to create BigQuery client errors at startup.
Cause: ADC is not available in the environment, or service_account_key is set but empty/invalid.
Fix: On GCP, confirm the workload's service account is attached. Off GCP, set service_account_key to an env.VAR_NAME whose value is the unescaped service account JSON, and verify the variable is populated:

```bash theme={null}
echo "$GCP_SERVICE_ACCOUNT_KEY" | head -c 40
```

### No rows appearing

Symptom: The plugin is enabled but the table stays empty.
Cause: Rows are written in batches, so very low traffic can delay the first write. The service account may also lack write permission.
Fix: Send some traffic and wait at least flush_interval_seconds, then confirm the service account has roles/bigquery.dataEditor on the dataset. Enable debug logging to surface any write errors:

```bash theme={null}
bifrost-http --log-level debug
```

### Missing conversation content

Symptom: input_history and output_message are empty.
Cause: disable_content_logging is true.
Fix: Set it to false if you want conversation content stored.
