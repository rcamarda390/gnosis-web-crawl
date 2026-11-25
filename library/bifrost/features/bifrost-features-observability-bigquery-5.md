---
title: "BigQuery: Table Schema (cont. 4)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/bigquery.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use BigQuery: Table Schema (cont. 4)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-bigquery.md
  - by-subject/bifrost/features/bifrost-features-observability-bigquery-4.md
  - by-subject/bifrost/features/bifrost-features-observability-bigquery-6.md
---

# BigQuery

> Source: https://docs.getbifrost.ai/features/observability/bigquery.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use BigQuery: Table Schema (cont. 4).

## Table Schema (cont. 4)

> [accordion] Agent Gateway (4 columns)
>
> | Column | Type | Description |
> | - | - | - |
> | agent_name | STRING | Registered agent name. |
> | a2a_task_id | STRING | A2A task ID, when available. |
> | a2a_task_state | STRING | Final observed task state. |
> | conversation_id | STRING | A2A context ID, when available. |

> [accordion] Custom & bookkeeping (4 columns)
>
> | Column | Type | Description |
> | - | - | - |
> | dimensions | STRING | JSON of request dimensions from x-bf-dim-* headers. |
> | labels | STRING | JSON of custom labels from config. |
> | request_headers | STRING | JSON of captured request headers matching configured patterns. |
> | inserted_at | TIMESTAMP | Time the row was inserted into BigQuery. |

> [accordion] CREATE TABLE statement (manual setup)
>
> If you prefer to manage the table yourself (with create_table_if_not_exists set to false), create the dataset and table before enabling the plugin. The UI's View table schema dialog generates the complete statement for your exact project/dataset/table/location. The outline below shows the structure — expand the accordions above for the full column list:
>
> ```sql theme={null}
> -- Step 1: Create the dataset (if it doesn't exist)
> CREATE SCHEMA IF NOT EXISTS my-gcp-project.bifrost_traces
> OPTIONS (
>   location = 'US'
> );
>
> -- Step 2: Create the traces table with partitioning and clustering
> CREATE TABLE IF NOT EXISTS my-gcp-project.bifrost_traces.traces
> (
>   trace_id STRING NOT NULL,
>   timestamp TIMESTAMP NOT NULL,
>   request_type STRING,
>   provider STRING,
>   model STRING,
>   virtual_key_id STRING,
>   -- ... remaining columns from the categories above ...
>   labels STRING,
>   inserted_at TIMESTAMP
> )
> PARTITION BY DATE(timestamp)
> CLUSTER BY provider, model, virtual_key_id;
> ```

## Table Schema (cont. 5)

> [!NOTE]
>
> Letting the plugin auto-create the table (the default) guarantees the schema stays in sync as new columns are added across Bifrost releases. If you manage the table manually, you may need to add new columns after an upgrade.

## Content & Header Capture

The plugin lets you control how much request detail lands in BigQuery:

* disable_content_logging — Set to true to omit conversation content. The input_history and output_message columns are left empty, while all metadata (tokens, cost, latency, attribution) is still recorded. Use this for privacy-sensitive workloads.

* request_headers — A list of header-name patterns whose values are captured into the request_headers column as a JSON map. Supports exact names (X-Tenant-ID) and wildcards (x-custom-*, or * for all headers).

  > [!WARNING]
  >
  > Using * captures all request headers, including sensitive ones like Authorization. Prefer explicit names or scoped wildcards.

* custom_labels — Static key-value pairs attached to every row in the labels column (JSON). Values support env.VAR_NAME, which is handy for environment or region tags.

* dimensions — Per-request dimensions sent via x-bf-dim-* headers are captured automatically into the dimensions column (JSON). No configuration required.
