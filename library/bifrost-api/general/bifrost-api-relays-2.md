---
title: "Relays: GET /api/relay-logs: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: GET /api/relay-logs: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-3.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: GET /api/relay-logs: responses (cont. 1).

## GET /api/relay-logs: responses (cont. 1)

- logs: array of RelayLog, required
  - id: string, required
  - timestamp: string (date-time), required
  - created_at: string (date-time), required
  - relay_name: string, required
  - kind: string, required. One of: call, job
  - method: string, required
  - path: string, required
  - route_path: string. The matched route's path glob. Absent when no route matched.
  - status: string, required. One of: success, error, cancelled
  - status_code: integer, required
  - streamed: boolean, required
  - billable: boolean, required
  - model: string
  - latency: number. Milliseconds from the pre-hooks to the end of the reply.
  - upstream_latency: number. Milliseconds blocked on the upstream socket. Absent when unmeasured.
  - overhead_latency: number. Bifrost overhead in milliseconds - total minus upstream. Absent when unmeasured.
  - overhead_breakdown: array of RelayOverheadBucket. Where the overhead was spent, by component.
    - name: string, required. Component the time was spent in, for example plugin.governance or core.
    - duration_us: number, required
  - bytes_out: integer (int64), required. Response body bytes forwarded to the caller.
  - cost: number. USD charged to budgets.
  - cost_per_request: number
  - cost_per_unit: number
  - extracted_cost: number
  - units: number
  - billed_units: number
  - input_tokens: integer
  - output_tokens: integer
  - total_tokens: integer
  - job_id: string
  - job_status: string
  - parent_log_id: string. On a job row, the id of the start call's log.
  - job_debug: object. On a job row, how Bifrost followed the job. Poll replies are not stored.
    - outcome: string. How the job ended. failed is a $0 settlement; unpriced has a blank cost.. One of: succeeded, failed, unpriced
    - polls: integer. Status checks Bifrost sent.
    - last_status: string. The job status last read from a reply.
    - last_http_status: integer. HTTP status of the poll that ended the job.
    - last_error: string. Why the job ended unpriced.

## GET /api/relay-logs: responses (cont. 2)

    - settled_by_request_id: string. The caller's status check that found the job finished; Bifrost's own poll then priced it.
    - settled_at: string (date-time)
  - user_id: string
  - user_name: string
  - user_email: string, nullable. Email of the user the request was attributed to, recorded at request time. Set by enterprise governance for user sessions and for virtual keys assigned to a user.
  - virtual_key_id: string
  - virtual_key_name: string
  - team_id: string
  - team_name: string
  - customer_id: string
  - customer_name: string
  - business_unit_id: string
  - business_unit_name: string
  - project_id: string
  - project_name: string
  - team_ids: array of string. Every team the call was attributed to, when the caller belongs to more than one.
  - team_names: array of string
  - customer_ids: array of string
  - customer_names: array of string
  - business_unit_ids: array of string
  - business_unit_names: array of string
  - session_id: string. Session identity resolved at ingress (x-bf-session-id), as on LLM and MCP log rows.
  - user_agent: string. Raw HTTP User-Agent of the calling client.
  - app: string. Client application detected from user_agent.
  - client_ip: string, nullable. The caller's IP, taken from the leftmost X-Forwarded-For entry, else X-Real-IP, else the TCP peer address. The headers are sent by the caller and not verified. Recorded only when logs_store.capture_client_ip is true.
  - request_id: string, required
  - request_body: string
  - response_body: string
  - content_hidden: boolean, required. True when request and response content was not persisted for this call.
  - plugin_logs: string. JSON-serialized plugin log entries grouped by plugin name.
  - budget_ids: array of string
  - rate_limit_ids: array of string
  - request_headers: object, map of string to string
  - response_headers: object, map of string to string
  - error_details: BifrostError. Error response from Bifrost
    - event_id: string
    - type: string
