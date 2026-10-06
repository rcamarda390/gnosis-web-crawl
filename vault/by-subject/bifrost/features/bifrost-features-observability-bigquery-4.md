---
title: "BigQuery: Table Schema (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/bigquery.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use BigQuery: Table Schema (cont. 1)."
relates_to: ["bifrost-features-observability-bigquery", "bifrost-features-observability-bigquery-3", "bifrost-features-observability-bigquery-5"]
---

# BigQuery

> Source: https://docs.getbifrost.ai/features/observability/bigquery.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use BigQuery: Table Schema (cont. 1).

## Table Schema (cont. 1)

  <Accordion title="Token detail breakdowns (15 columns)">
    | Column | Type | Description |
    | - | - | - |
    | `cached_read_tokens` | `INT64` | Prompt tokens served from the provider prompt cache. |
    | `cached_write_tokens` | `INT64` | Prompt tokens written to the provider prompt cache. |
    | `cached_write_tokens_5m` | `INT64` | Prompt tokens written to the 5m cache tier (Anthropic). |
    | `cached_write_tokens_1h` | `INT64` | Prompt tokens written to the 1h cache tier (Anthropic). |
    | `input_text_tokens` | `INT64` | Text-modality input tokens. |
    | `input_audio_tokens` | `INT64` | Audio-modality input tokens. |
    | `input_image_tokens` | `INT64` | Image-modality input tokens. |
    | `reasoning_tokens` | `INT64` | Reasoning tokens (OpenAI o-series, Claude extended thinking). |
    | `accepted_prediction_tokens` | `INT64` | Tokens matched against predicted output. |
    | `rejected_prediction_tokens` | `INT64` | Tokens rejected from predicted output. |
    | `citation_tokens` | `INT64` | Citation tokens (grounded models). |
    | `num_search_queries` | `INT64` | Number of search queries performed. |
    | `output_text_tokens` | `INT64` | Text-modality output tokens. |
    | `output_audio_tokens` | `INT64` | Audio-modality output tokens. |
    | `output_image_tokens` | `INT64` | Image-modality output tokens. |
  </Accordion>

  <Accordion title="Conversation content — JSON strings (4 columns)">
    | Column | Type | Description |
    | - | - | - |
    | `input_history` | `STRING` | JSON of input messages. Omitted when `disable_content_logging` is `true`. |
    | `output_message` | `STRING` | JSON of output messages. Omitted when `disable_content_logging` is `true`. |
    | `params` | `STRING` | JSON of request parameters. **Written regardless of `disable_content_logging`.** |
    | `tools` | `STRING` | JSON of tool definitions, including tool names, descriptions, and parameter schemas. **Written regardless of `disable_content_logging`.** |

## Table Schema (cont. 2)

    <Warning>
      `disable_content_logging` gates `input_history` and `output_message` only. `params` and `tools` are always written. Tool definitions frequently describe internal APIs and business logic. If that is sensitive in your deployment, do not rely on this flag alone.
    </Warning>
  </Accordion>

  <Accordion title="Error info (4 columns)">
    | Column | Type | Description |
    | - | - | - |
    | `error_type` | `STRING` | Error type classification. |
    | `error_code` | `STRING` | Error code. |
    | `error_message` | `STRING` | Error message details. |
    | `finish_reason` | `STRING` | LLM finish reason. |
  </Accordion>

  <Accordion title="Response metadata (6 columns)">
    | Column | Type | Description |
    | - | - | - |
    | `response_id` | `STRING` | Provider's response ID. |
    | `response_object` | `STRING` | Provider's response object type. |
    | `response_created` | `STRING` | Provider's response created timestamp/id. |
    | `system_fingerprint` | `STRING` | Provider's system fingerprint. |
    | `service_tier` | `STRING` | Provider service tier (e.g. `default`, `scale`, `priority`). |
    | `total_chunks` | `INT64` | Total streaming chunks received. |
  </Accordion>
