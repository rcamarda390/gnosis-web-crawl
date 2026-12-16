---
title: "Logging: GET /api/logs/{id}/trace: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/{id}/trace: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-79.md
  - by-subject/bifrost-api/general/bifrost-api-logging-81.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/{id}/trace: responses.

## GET /api/logs/{id}/trace: responses

Response 200: Successful response

Content type: application/json. Schema: object
The causal chain behind one request, ordered by fallback index

- root_id: string, required. ID of the chain's root request
- chain_length: integer, required. Number of nodes returned
- nodes: array of object, required
  - id: string, required
  - fallback_index: integer, required
  - timestamp: string (date-time), required
  - provider: string, required
  - model: string, required
  - status: string, required
  - stop_reason: string
  - latency_ms: number
  - upstream_latency_ms: number
  - overhead_latency_ms: number
  - number_of_retries: integer
  - attempts: array of object. Retry attempts, up to 20
    - attempt: integer
    - key_name: string
    - fail_reason: string
    - triggered_rotation: boolean
  - error: object
    - status_code: integer
    - type: string
    - code: string
    - message: string. Truncated to 300 characters
  - cache: object
    - hit: boolean
    - hit_type: string
    - similarity: number
    - threshold: number
  - guardrails: array of object. Guardrail judge calls, up to 20
    - phase: string
    - rule_name: string
    - guardrail_name: string
    - action: string
    - reason: string
  - plugin_logs: array of object. Plugin log lines in the order they happened, up to 20
    - plugin: string
    - timestamp: string
    - level: string
    - message: string
  - routing_engine_logs: array of string. The most recent routing engine log lines, up to 20
  - overhead_breakdown: array of object. Self-time spans of Bifrost's own overhead
    - name: string
    - duration_ms: number
- truncated_chain: boolean, required. True when the chain has more fallback hops than were returned
- final_status: string. Status of the chain's last hop. Omitted when the chain is truncated.

Response 404: The request, or the root of its chain, was not found or is not visible to the caller. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/mcp-logs

Get MCP tool logs

Retrieves MCP tool execution logs with filtering, search, and pagination via query parameters.

Operation ID: getMCPLogs. Auth: ManagementBearerAuth or BasicAuth.
