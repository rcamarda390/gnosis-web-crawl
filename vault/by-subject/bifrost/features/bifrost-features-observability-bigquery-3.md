---
title: "BigQuery: Configuration (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/bigquery.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use BigQuery: Configuration (cont. 2)."
relates_to: ["bifrost-features-observability-bigquery", "bifrost-features-observability-bigquery-2", "bifrost-features-observability-bigquery-4"]
---

# BigQuery

> Source: https://docs.getbifrost.ai/features/observability/bigquery.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use BigQuery: Configuration (cont. 2).

## Configuration (cont. 2)

    | Field | Type | Required | Default | Description |
    | - | - | - | - | - |
    | `project_id` | `string` | ✅ Yes | — | GCP project that contains the dataset. |
    | `dataset_id` | `string` | No | `bifrost_traces` | BigQuery dataset name. |
    | `table_id` | `string` | No | `traces` | BigQuery table name. |
    | `location` | `string` | No | `US` | Dataset location/region. |
    | `service_account_key` | `string \| EnvVar` | No | — | Service account JSON for auth. Omit to use ADC. Supports `env.VAR_NAME`. |
    | `create_table_if_not_exists` | `boolean` | No | `true` | Auto-create the dataset and table if missing. |
    | `flush_interval_seconds` | `integer` | No | `5` | Interval between buffer flushes, in seconds. Must be `> 0`. |
    | `buffer_size` | `integer` | No | `500` | Max rows to buffer before forcing a flush. Must be `> 0`. |
    | `disable_content_logging` | `boolean` | No | `false` | When `true`, conversation content columns (`input_history`, `output_message`) are omitted. |
    | `request_headers` | `string[]` | No | — | Request-header name patterns to capture into the `request_headers` column. Supports exact names and wildcards (`x-custom-*`, `*`). |
    | `custom_labels` | `object` | No | — | Arbitrary key-value pairs stored as JSON in the `labels` column. Values support `env.VAR_NAME`. |
    | `plugin_span_filter` | `object` | No | — | Controls which plugin spans contribute to the stored row. See [Plugin Span Filtering](#plugin-span-filtering). |
  </Tab>
</Tabs>

***

## Table Schema

The traces table is **partitioned by `DATE(timestamp)`** and **clustered by `provider`, `model`, `virtual_key_id`**. Partitioning keeps time-range queries cheap (BigQuery prunes partitions), and clustering speeds up filtering by provider, model, or virtual key.

Each row corresponds to one trace — one full LLM request lifecycle. The columns you will reach for most are `timestamp`, `provider`, `model`, `status`, `latency_ms`, `total_tokens`, and `cost`, plus the governance columns (`team_name`, `customer_name`, `virtual_key_name`) for attribution. Expand a category below for the full column list.

<AccordionGroup>
  <Accordion title="Core identifiers (10 columns)">
    | Column | Type | Description |
    | - | - | - |
    | `trace_id` | `STRING` | Unique trace identifier (required). |
    | `request_id` | `STRING` | Bifrost request ID. |
    | `timestamp` | `TIMESTAMP` | Trace start time (partition key, required). |
    | `request_type` | `STRING` | `chat.completion`, `text.completion`, `embedding`, `speech`, `transcription`, or `responses`. |
    | `provider` | `STRING` | LLM provider name. |
    | `model` | `STRING` | Requested model name. |
    | `response_model` | `STRING` | Actual model used in the response. |
    | `status` | `STRING` | `success` or `error`. |
    | `stream` | `BOOL` | Whether this was a streaming request. |
    | `latency_ms` | `FLOAT64` | Total trace latency in milliseconds. |
  </Accordion>

  <Accordion title="Token usage & cost (4 columns)">
    | Column | Type | Description |
    | - | - | - |
    | `prompt_tokens` | `INT64` | Prompt/input tokens. |
    | `completion_tokens` | `INT64` | Completion/output tokens. |
    | `total_tokens` | `INT64` | Total token count. |
    | `cost` | `FLOAT64` | Request cost in USD. |
  </Accordion>
