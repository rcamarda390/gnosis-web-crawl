---
title: "Logging: GET /api/logs/histogram/latency: parameters (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/histogram/latency: parameters (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-35.md
  - by-subject/bifrost-api/general/bifrost-api-logging-37.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/histogram/latency: parameters (cont. 2).

## GET /api/logs/histogram/latency: parameters (cont. 2)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| apps | query | no | string | Detected client apps to filter by. Send a JSON array of strings or a comma-separated list. |
| agent_names | query | no | string | Comma-separated list of registered agent names whose context IDs correlate the matching logs |
| session_id | query | no | string | Exact Bifrost session ID used for key stickiness and request correlation |
| agent_correlation_id | query | no | string | Exact caller-supplied agent correlation ID (the x-bf-agent-correlation-id request header) |
| complexity_tiers | query | no | string | Comma-separated list of routing complexity tiers to filter by (SIMPLE, MEDIUM, COMPLEX, or the legacy REASONING tier recorded on historical rows before it was merged into COMPLEX) |
| complexity_mechanisms | query | no | string | Comma-separated list of complexity decision mechanisms to filter by (semantic, decision, llm, session, or skipped) |
| cache_hit_types | query | no | string | Comma-separated list of cache hit types to filter by |
| guardrail_outcomes | query | no | string | Comma-separated list of guardrail outcomes to filter by. blocked matches requests a guardrail intervened on; detected matches detect-only guardrail matches. Several values are OR-ed together. |
| guardrail_actions | query | no | string | Comma-separated list of guardrail match actions to filter by: blocked, redacted (content masked or rewritten), detected (flagged, request continued) or monitored (matched but not enforced). Several values are OR-ed together. guardrail_rule_ids, guardrail_profile_ids and guardrail_phases must hold on the same recorded match. |
| guardrail_rule_ids | query | no | string | Comma-separated list of guardrail rule IDs a recorded guardrail match must name |
| guardrail_profile_ids | query | no | string | Comma-separated list of guardrail profile IDs a recorded guardrail match must name |

## GET /api/logs/histogram/latency: parameters (cont. 3)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| guardrail_phases | query | no | string | Comma-separated list of phases (input, output) a recorded guardrail match must be in |
| metadata_<key> | query | no | string | Filter on custom log metadata. Replace <key> with the metadata key, for example metadata_team=search. Repeat with different keys to require all of them; the value must match exactly. Keys may use letters, digits, ., _ and -, up to 256 characters; other keys are ignored. List the keys in use with GET /api/logs/filterdata?dimensions=metadata_keys. |
| content_search | query | no | string | Search in request/response content |
| request_id | query | no | string | Exact lookup on a log ID (which is the request ID). Takes precedence over the time range — start_time/end_time/period are ignored when it is set. roots_only is ignored too, so an ID naming a fallback child returns that child rather than collapsing it into its root. |

## GET /api/logs/histogram/latency: responses

Response 200: Successful response

Content type: application/json. Schema: object
Time-bucketed latency histogram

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

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
