---
title: "BigQuery: Table Schema"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/bigquery.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use BigQuery: Table Schema."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-bigquery.md
  - by-subject/bifrost/features/bifrost-features-observability-bigquery-2.md
  - by-subject/bifrost/features/bifrost-features-observability-bigquery-4.md
---

# BigQuery

> Source: https://docs.getbifrost.ai/features/observability/bigquery.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use BigQuery: Table Schema.

## Table Schema

The traces table is partitioned by DATE(timestamp) and clustered by provider, model, virtual_key_id. Partitioning keeps time-range queries cheap (BigQuery prunes partitions), and clustering speeds up filtering by provider, model, or virtual key.

Each row corresponds to one completed trace, including LLM requests and Agent Gateway operations. The columns you will reach for most are timestamp, provider, model, status, latency_ms, total_tokens, and cost, plus the governance columns (team_name, customer_name, virtual_key_name) for attribution. Expand a category below for the full column list.

> [accordion] Core identifiers (10 columns)
>
> | Column | Type | Description |
> | - | - | - |
> | trace_id | STRING | Unique trace identifier (required). |
> | request_id | STRING | Bifrost request ID. |
> | timestamp | TIMESTAMP | Trace start time (partition key, required). |
> | request_type | STRING | chat.completion, text.completion, embedding, speech, transcription, or responses. |
> | provider | STRING | LLM provider name. |
> | model | STRING | Requested model name. |
> | response_model | STRING | Actual model used in the response. |
> | status | STRING | success or error. |
> | stream | BOOL | Whether this was a streaming request. |
> | latency_ms | FLOAT64 | Total trace latency in milliseconds. |

> [accordion] Token usage & cost (4 columns)
>
> | Column | Type | Description |
> | - | - | - |
> | prompt_tokens | INT64 | Prompt/input tokens. |
> | completion_tokens | INT64 | Completion/output tokens. |
> | total_tokens | INT64 | Total token count. |
> | cost | FLOAT64 | Request cost in USD. |

## Table Schema (cont. 1)

> [accordion] Token detail breakdowns (15 columns)
>
> | Column | Type | Description |
> | - | - | - |
> | cached_read_tokens | INT64 | Prompt tokens served from the provider prompt cache. |
> | cached_write_tokens | INT64 | Prompt tokens written to the provider prompt cache. |
> | cached_write_tokens_5m | INT64 | Prompt tokens written to the 5m cache tier (Anthropic). |
> | cached_write_tokens_1h | INT64 | Prompt tokens written to the 1h cache tier (Anthropic). |
> | input_text_tokens | INT64 | Text-modality input tokens. |
> | input_audio_tokens | INT64 | Audio-modality input tokens. |
> | input_image_tokens | INT64 | Image-modality input tokens. |
> | reasoning_tokens | INT64 | Reasoning tokens (OpenAI o-series, Claude extended thinking). |
> | accepted_prediction_tokens | INT64 | Tokens matched against predicted output. |
> | rejected_prediction_tokens | INT64 | Tokens rejected from predicted output. |
> | citation_tokens | INT64 | Citation tokens (grounded models). |
> | num_search_queries | INT64 | Number of search queries performed. |
> | output_text_tokens | INT64 | Text-modality output tokens. |
> | output_audio_tokens | INT64 | Audio-modality output tokens. |
> | output_image_tokens | INT64 | Image-modality output tokens. |
