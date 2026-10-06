---
title: "BigQuery: Plugin Span Filtering"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/bigquery.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use BigQuery: Plugin Span Filtering."
relates_to: ["bifrost-features-observability-bigquery", "bifrost-features-observability-bigquery-6"]
---

# BigQuery

> Source: https://docs.getbifrost.ai/features/observability/bigquery.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use BigQuery: Plugin Span Filtering.

## Plugin Span Filtering

By default every plugin's pre- and post-hook execution contributes its latency to the stored row. Use `plugin_span_filter` inside the BigQuery plugin config to control which plugin spans count toward the flattened latency columns (`plugin_pre_latency_ms` / `plugin_post_latency_ms`).

**Via config.json** (inside the BigQuery plugin config):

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

**Via the UI:** Open the **Observability** page, select the **BigQuery** connector, and click **Configure Plugin Tracing**. Toggle individual plugins on or off and save.

**Filter modes:**

| Mode | Behaviour |
| - | - |
| `exclude` | Count all plugins **except** those listed. |
| `include` | Count **only** the listed plugins. |

**Plugin names:** list each plugin using the exact name shown in the **Configure Plugin Tracing** sheet. Note that some plugins are registered under a different name than their config key — for example the enterprise prompts and governance plugins appear as `enterprise-prompts` and `enterprise-governance`. Common names include `telemetry`, `logging`, `otel`, `semantic_cache`, `compat`, `maxim`, `enterprise-prompts`, `enterprise-governance`, `datadog`, `bigquery`, and `guardrails`.

<Note>
  Unlike the OTEL and Datadog connectors, BigQuery has no span tree — a filtered plugin span's latency is simply omitted from the flattened row, and no re-parenting occurs. Each observability connector has its own independent `plugin_span_filter`. It follows the standard plugin config precedence rules; to make a config.json value override UI-saved DB settings on restart, set `source_of_truth: "config.json"`. See [Source of Truth & Reconciliation](/deployment-guides/config-json/source-of-truth) for details.
</Note>

***

## Troubleshooting

### Table or dataset not found

**Symptom:** Errors about a missing dataset or table on startup.
**Cause:** `create_table_if_not_exists` is `false` and the table does not exist, or the service account lacks create permissions.
**Fix:** Either enable auto-creation, or run the [CREATE TABLE statement](#create-table-statement) manually and grant the service account `roles/bigquery.dataEditor`.

### Authentication failures

**Symptom:** `failed to create BigQuery client` errors at startup.
**Cause:** ADC is not available in the environment, or `service_account_key` is set but empty/invalid.
**Fix:** On GCP, confirm the workload's service account is attached. Off GCP, set `service_account_key` to an `env.VAR_NAME` whose value is the **unescaped** service account JSON, and verify the variable is populated:

```bash theme={null}
echo "$GCP_SERVICE_ACCOUNT_KEY" | head -c 40
```

### No rows appearing

**Symptom:** The plugin is enabled but the table stays empty.
**Cause:** Rows are written in batches, so very low traffic can delay the first write. The service account may also lack write permission.
**Fix:** Send some traffic and wait at least `flush_interval_seconds`, then confirm the service account has `roles/bigquery.dataEditor` on the dataset. Enable debug logging to surface any write errors:

```bash theme={null}
bifrost-http --log-level debug
```

### Missing conversation content

**Symptom:** `input_history` and `output_message` are empty.
**Cause:** `disable_content_logging` is `true`.
**Fix:** Set it to `false` if you want conversation content stored.

***

## Next Steps

* **[OpenTelemetry (OTel)](/features/observability/otel)** — Stream traces to any OTLP-compatible backend.
* **[Datadog](/features/observability/datadog)** — Native Datadog APM and LLM Observability integration.
* **[Built-in Observability](/features/observability/default)** — Local logging for development and simple deployments.
* **[Telemetry](/features/telemetry)** — Prometheus metrics and dashboards.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
