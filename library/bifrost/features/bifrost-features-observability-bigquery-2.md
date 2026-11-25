---
title: "BigQuery: Configuration (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/bigquery.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use BigQuery: Configuration (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-bigquery.md
  - by-subject/bifrost/features/bifrost-features-observability-bigquery-3.md
---

# BigQuery

> Source: https://docs.getbifrost.ai/features/observability/bigquery.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use BigQuery: Configuration (cont. 1).

## Configuration (cont. 1)

> [tab] config.json
>
> ### Minimal (ADC)
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "bigquery",
>       "config": {
>         "project_id": "my-gcp-project"
>       }
>     }
>   ]
> }
> ```
>
> ### Full configuration
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "bigquery",
>       "config": {
>         "project_id": "my-gcp-project",
>         "dataset_id": "bifrost_traces",
>         "table_id": "traces",
>         "location": "US",
>         "service_account_key": "env.GCP_SERVICE_ACCOUNT_KEY",
>         "create_table_if_not_exists": true,
>         "flush_interval_seconds": 5,
>         "buffer_size": 500,
>         "disable_content_logging": false,
>         "request_headers": ["X-Tenant-ID", "x-custom-*"],
>         "custom_labels": {
>           "environment": "production",
>           "region": "env.DEPLOY_REGION"
>         }
>       }
>     }
>   ]
> }
> ```
>
> When using a service account key, set the environment variable to the unescaped JSON:
>
> ```bash theme={null}
> export GCP_SERVICE_ACCOUNT_KEY='{"type":"service_account","project_id":"...", ...}'
> ```
>
> ### Field reference
>
> | Field | Type | Required | Default | Description |
> | - | - | - | - | - |
> | project_id | string | ✅ Yes | — | GCP project that contains the dataset. |
> | dataset_id | string | No | bifrost_traces | BigQuery dataset name. |
> | table_id | string | No | traces | BigQuery table name. |
> | location | string | No | US | Dataset location/region. |
> | service_account_key | string \| EnvVar | No | — | Service account JSON for auth. Omit to use ADC. Supports env.VAR_NAME. |
> | create_table_if_not_exists | boolean | No | true | Auto-create the dataset and table if missing. |
> | flush_interval_seconds | integer | No | 5 | Interval between buffer flushes, in seconds. Must be > 0. |

## Configuration (cont. 2)

> | buffer_size | integer | No | 500 | Max rows to buffer before forcing a flush. Must be > 0. |
> | disable_content_logging | boolean | No | false | When true, conversation content columns (input_history, output_message) are omitted. |
> | excluded_attributes | string[] | No | — | Column names to leave unwritten on every row, so they read as NULL. See Excluding Columns. |
> | export_raw_payloads | boolean | No | false | When true, stores the raw provider request/response bodies in the raw_request and raw_response columns. Requires the provider's store_raw_request_response; suppressed by disable_content_logging. Bodies over 256 KB are dropped. Guardrail redaction still applies; raw bodies carry provider-specific fields the normalized view does not. |
> | request_headers | string[] | No | — | Request-header name patterns to capture into the request_headers column. Supports exact names and wildcards (x-custom-*, *). |
> | custom_labels | object | No | — | Arbitrary key-value pairs stored as JSON in the labels column. Values support env.VAR_NAME. |
> | plugin_span_filter | object | No | — | Controls which plugin spans contribute to the stored row. See Plugin Span Filtering. |
