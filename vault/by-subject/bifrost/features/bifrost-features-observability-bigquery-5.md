---
title: "BigQuery: Table Schema (cont. 3)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/bigquery.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use BigQuery: Table Schema (cont. 3)."
relates_to: ["bifrost-features-observability-bigquery", "bifrost-features-observability-bigquery-4", "bifrost-features-observability-bigquery-6"]
---

# BigQuery

> Source: https://docs.getbifrost.ai/features/observability/bigquery.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use BigQuery: Table Schema (cont. 3).

## Table Schema (cont. 3)

  <Accordion title="Governance attribution (16 columns)">
    | Column | Type | Description |
    | - | - | - |
    | `selected_key_id` / `selected_key_name` | `STRING` | Selected API key. |
    | `virtual_key_id` / `virtual_key_name` | `STRING` | Virtual key. |
    | `routing_rule_id` / `routing_rule_name` | `STRING` | Routing rule. |
    | `team_id` / `team_name` | `STRING` | Team. |
    | `customer_id` / `customer_name` | `STRING` | Customer. |
    | `business_unit_id` / `business_unit_name` | `STRING` | Business unit. |
    | `user_id` / `user_name` | `STRING` | User. |
    | `project_id` / `project_name` | `STRING` | Project the request was scoped to. Not to be confused with the `project_id` in this plugin's own config, which is the GCP project holding the dataset. |
  </Accordion>

  <Accordion title="Routing & retry (2 columns)">
    | Column | Type | Description |
    | - | - | - |
    | `num_retries` | `INT64` | Number of retries. |
    | `fallback_index` | `INT64` | Fallback provider index. |
  </Accordion>

  <Accordion title="Latency breakdown (5 columns)">
    | Column | Type | Description |
    | - | - | - |
    | `llm_latency_ms` | `FLOAT64` | LLM call span latency. |
    | `http_latency_ms` | `FLOAT64` | HTTP request span latency. |
    | `plugin_pre_latency_ms` | `FLOAT64` | Sum of pre-hook plugin span durations. |
    | `plugin_post_latency_ms` | `FLOAT64` | Sum of post-hook plugin span durations. |
    | `time_to_first_token_ms` | `FLOAT64` | Time to first token (streaming). |
  </Accordion>

  <Accordion title="Session & trace context (3 columns)">
    | Column | Type | Description |
    | - | - | - |
    | `session_id` | `STRING` | Session ID from the `x-bf-session-id` header. |
    | `parent_trace_id` | `STRING` | Parent trace ID from a W3C `traceparent`. |
    | `num_spans` | `INT64` | Number of spans in the trace. |
  </Accordion>

## Table Schema (cont. 4)

  <Accordion title="Custom & bookkeeping (4 columns)">
    | Column | Type | Description |
    | - | - | - |
    | `dimensions` | `STRING` | JSON of request dimensions from `x-bf-dim-*` headers. |
    | `labels` | `STRING` | JSON of custom labels from config. |
    | `request_headers` | `STRING` | JSON of captured request headers matching configured patterns. |
    | `inserted_at` | `TIMESTAMP` | Time the row was inserted into BigQuery. |
  </Accordion>

  <Accordion title="CREATE TABLE statement (manual setup)" id="create-table-statement">
    If you prefer to manage the table yourself (with `create_table_if_not_exists` set to `false`), create the dataset and table before enabling the plugin. The UI's **View table schema** dialog generates the complete statement for your exact project/dataset/table/location. The outline below shows the structure — expand the accordions above for the full column list:

    ```sql theme={null}
    -- Step 1: Create the dataset (if it doesn't exist)
    CREATE SCHEMA IF NOT EXISTS `my-gcp-project.bifrost_traces`
    OPTIONS (
      location = 'US'
    );

    -- Step 2: Create the traces table with partitioning and clustering
    CREATE TABLE IF NOT EXISTS `my-gcp-project.bifrost_traces.traces`
    (
      trace_id STRING NOT NULL,
      timestamp TIMESTAMP NOT NULL,
      request_type STRING,
      provider STRING,
      model STRING,
      virtual_key_id STRING,
      -- ... remaining columns from the categories above ...
      labels STRING,
      inserted_at TIMESTAMP
    )
    PARTITION BY DATE(timestamp)
    CLUSTER BY provider, model, virtual_key_id;
    ```
  </Accordion>
</AccordionGroup>

<Note>
  Letting the plugin auto-create the table (the default) guarantees the schema stays in sync as new columns are added across Bifrost releases. If you manage the table manually, you may need to add new columns after an upgrade.
</Note>

***
