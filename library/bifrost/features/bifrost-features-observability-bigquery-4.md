---
title: "BigQuery: Table Schema (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/bigquery.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use BigQuery: Table Schema (cont. 2)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-bigquery.md
  - by-subject/bifrost/features/bifrost-features-observability-bigquery-3.md
  - by-subject/bifrost/features/bifrost-features-observability-bigquery-5.md
---

# BigQuery

> Source: https://docs.getbifrost.ai/features/observability/bigquery.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use BigQuery: Table Schema (cont. 2).

## Table Schema (cont. 2)

> [accordion] Conversation content — JSON strings (4 columns)
>
> | Column | Type | Description |
> | - | - | - |
> | input_history | STRING | JSON of input messages. Omitted when disable_content_logging is true. |
> | output_message | STRING | JSON of output messages. Omitted when disable_content_logging is true. |
> | params | STRING | JSON of request parameters. Written regardless of disable_content_logging. |
> | tools | STRING | JSON of tool definitions, including tool names, descriptions, and parameter schemas. Written regardless of disable_content_logging. |
>
> > [!WARNING]
> >
> > disable_content_logging gates input_history and output_message only. params and tools are always written. Tool definitions frequently describe internal APIs and business logic. If that is sensitive in your deployment, do not rely on this flag alone.

> [accordion] Error info (4 columns)
>
> | Column | Type | Description |
> | - | - | - |
> | error_type | STRING | Error type classification. |
> | error_code | STRING | Error code. |
> | error_message | STRING | Error message details. |
> | finish_reason | STRING | LLM finish reason. |

> [accordion] Response metadata (6 columns)
>
> | Column | Type | Description |
> | - | - | - |
> | response_id | STRING | Provider's response ID. |
> | response_object | STRING | Provider's response object type. |
> | response_created | STRING | Provider's response created timestamp/id. |
> | system_fingerprint | STRING | Provider's system fingerprint. |
> | service_tier | STRING | Provider service tier (e.g. default, scale, priority). |
> | total_chunks | INT64 | Total streaming chunks received. |

## Table Schema (cont. 3)

> [accordion] Governance attribution (19 columns)
>
> | Column | Type | Description |
> | - | - | - |
> | selected_key_id / selected_key_name | STRING | Selected API key. |
> | virtual_key_id / virtual_key_name | STRING | Virtual key. |
> | routing_rule_id / routing_rule_name | STRING | Routing rule. |
> | team_id / team_name | STRING | Team. |
> | customer_id / customer_name | STRING | Customer. |
> | business_unit_id / business_unit_name | STRING | Business unit. |
> | user_id / user_name | STRING | User. |
> | project_id / project_name | STRING | Project the request was scoped to. Not to be confused with the project_id in this plugin's own config, which is the GCP project holding the dataset. |
> | prompt_id / prompt_name / prompt_version | STRING | Stored prompt the request ran. Empty when the request named no prompt. |

> [accordion] Routing & retry (2 columns)
>
> | Column | Type | Description |
> | - | - | - |
> | num_retries | INT64 | Number of retries. |
> | fallback_index | INT64 | Fallback provider index. |

> [accordion] Latency breakdown (5 columns)
>
> | Column | Type | Description |
> | - | - | - |
> | llm_latency_ms | FLOAT64 | LLM call span latency. |
> | http_latency_ms | FLOAT64 | HTTP request span latency. |
> | plugin_pre_latency_ms | FLOAT64 | Sum of pre-hook plugin span durations. |
> | plugin_post_latency_ms | FLOAT64 | Sum of post-hook plugin span durations. |
> | time_to_first_token_ms | FLOAT64 | Time to first token (streaming). |

> [accordion] Session & trace context (3 columns)
>
> | Column | Type | Description |
> | - | - | - |
> | session_id | STRING | Session ID from the x-bf-session-id header. |
> | parent_trace_id | STRING | Parent trace ID from a W3C traceparent. |
> | num_spans | INT64 | Number of spans in the trace. |
