---
title: "Logging: GET /api/logs/dashboard: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/dashboard: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-10.md
  - by-subject/bifrost-api/general/bifrost-api-logging-12.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/dashboard: responses (cont. 1).

## GET /api/logs/dashboard: responses (cont. 1)

- meta: object. Parameters the dashboard data was computed with
  - generated_at: string (date-time). UTC time the response was assembled
  - bucket_size_seconds: integer (int64). Width of every histogram bucket, derived from the time range
  - start_time: string (date-time). Resolved start of the queried range
  - end_time: string (date-time). Resolved end of the queried range
- overview: object. Overview tab metrics
  - stats: LogStats. Log statistics
    - total_requests: integer (int64), required
    - total_tokens: integer (int64), required
    - total_cost: number, required
    - average_latency: number, required
    - success_rate: number, required. Percentage of completed provider attempts that succeeded
    - user_facing_success_rate: number, required. Percentage of user requests that ultimately succeeded, counting fallback chains as one request
    - user_facing_total_requests: integer (int64), required. Count of root requests used as the denominator for user_facing_success_rate
    - cache_hit_rate_total_requests: integer (int64). Completed requests used as the local-cache hit-rate denominator
    - direct_cache_hits: integer (int64). Number of direct local-cache hits
    - semantic_cache_hits: integer (int64). Number of semantic local-cache hits
  - requests: object. Time-bucketed request count histogram
    - buckets: array of object
      - timestamp: string (date-time)
      - count: integer (int64)
      - success: integer (int64)
      - error: integer (int64)
    - bucket_size_seconds: integer (int64)
  - tokens: object. Time-bucketed token usage histogram
    - buckets: array of object
      - timestamp: string (date-time)
      - prompt_tokens: integer (int64)
      - completion_tokens: integer (int64)
      - total_tokens: integer (int64)
    - bucket_size_seconds: integer (int64)
  - cost: object. Time-bucketed cost histogram with model breakdown
    - buckets: array of object
      - timestamp: string (date-time)
      - total_cost: number

## GET /api/logs/dashboard: responses (cont. 2)

      - by_model: object, map of string to number. Cost breakdown by model name
    - bucket_size_seconds: integer (int64)
    - models: array of string. List of models present in the histogram
  - models: object. Time-bucketed model usage histogram
    - buckets: array of object
      - timestamp: string (date-time)
      - by_model: object, map of string to object. Usage breakdown by model name
    - bucket_size_seconds: integer (int64)
    - models: array of string
  - latency: object. Time-bucketed latency histogram
    - buckets: array of object
      - timestamp: string (date-time)
      - avg_latency: number
      - p90_latency: number
      - p95_latency: number
      - p99_latency: number
      - avg_overhead: number. Average Bifrost overhead in milliseconds (total minus upstream latency). Always 0 for MCP tool calls, which record no overhead.
      - p90_overhead: number. 90th percentile Bifrost overhead in milliseconds. Always 0 for MCP tool calls.
      - p95_overhead: number. 95th percentile Bifrost overhead in milliseconds. Always 0 for MCP tool calls.
      - p99_overhead: number. 99th percentile Bifrost overhead in milliseconds. Always 0 for MCP tool calls.
      - total_requests: integer (int64)
    - bucket_size_seconds: integer (int64)
- provider_usage: object. Provider Usage tab metrics
  - cost: object. Time-bucketed cost histogram with provider breakdown
    - buckets: array of object
      - timestamp: string (date-time)
      - total_cost: number
      - by_provider: object, map of string to number. Cost breakdown by provider name
    - bucket_size_seconds: integer (int64)
    - providers: array of string
  - tokens: object. Time-bucketed token histogram with provider breakdown
    - buckets: array of object
      - timestamp: string (date-time)
      - by_provider: object, map of string to object. Token usage breakdown by provider name
    - bucket_size_seconds: integer (int64)
    - providers: array of string
