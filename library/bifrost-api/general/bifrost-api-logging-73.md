---
title: "Logging: GET /api/logs/{id}: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/{id}: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-72.md
  - by-subject/bifrost-api/general/bifrost-api-logging-74.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/{id}: responses.

## GET /api/logs/{id}: responses

Response 200: Successful response

Content type: application/json. Schema: LogEntry
Log entry

- id: string
- project_id: string, nullable. The governance project the request was scoped to, or null when it named none. This is the resolved project, not the header the caller sent.
- project_name: string, nullable. The project's name as it stood when the request was served, kept on the row so it still reads correctly after a rename or a delete.
- parent_request_id: string
- provider: string
- model: string
- status: string. One of: processing, success, error
- object: string
- timestamp: string (date-time)
- number_of_retries: integer
- fallback_index: integer
- latency: number
- cost: number
- selected_key_id: string
- selected_key_name: string
- virtual_key_id: string
- virtual_key_name: string, nullable
- routing_engines_used: array of string. Routing engines that acted on this request (governance, routing-rule, loadbalancing, model-catalog, circuit-breaker, session-affinity, core). core records fallback transitions; loadbalancing and circuit-breaker appear only in Bifrost Enterprise.
- tool_call_names: array of string, nullable. Distinct function names the response called. Always recorded, even when content logging is disabled, and kept on the log row in hybrid storage mode. Use the tool_call_names query filter to search on it. Full tool calls with arguments are in tool_calls and are available only when content is retained.
- routing_rule_id: string, nullable
- routing_rule_name: string, nullable
- model_router_id: string, nullable. The model router that took the request; omitted when none did.
- model_router_name: string, nullable
- complexity_tier: string, nullable. Complexity tier used for routing; null when no routing rule referenced complexity_tier. REASONING is historical-only — it was merged into COMPLEX and is never emitted for new requests, but survives in log rows recorded under the old scheme.. One of: SIMPLE, MEDIUM, COMPLEX, REASONING

## GET /api/logs/{id}: responses (cont. 1)

- complexity_mechanism: string or null. How the effective complexity tier was determined. decision means the configured decision model supplied the tier; session means retained session state supplied it; skipped means classification was demanded but produced no tier.. One of: semantic, decision, llm, session, skipped, None
- complexity_score: number, nullable. Similarity score of the nearest reference phrase behind the tier. Absent for decision-model, LLM, session, and skipped decisions.
- session_id: string, nullable. Raw opaque Bifrost session ID resolved at ingress for key stickiness and request correlation.
- user_email: string, nullable. Email of the user the request was attributed to, recorded at request time. Set by enterprise governance for user sessions and for virtual keys assigned to a user.
- client_ip: string, nullable. The caller's IP, taken from the leftmost X-Forwarded-For entry, else X-Real-IP, else the TCP peer address. The headers are sent by the caller and not verified. Recorded only when logs_store.capture_client_ip is true.
- child_count: integer. Rows nesting under this one (fallback attempts, and settled async cost rows). Present only on roots_only responses.
- children_cost: number. Cost summed over those nested rows, under the same filters as the listing. Present only on roots_only responses.
- children_tokens: integer. Tokens summed over those nested rows, under the same filters as the listing. Present only on roots_only responses.
- session_child_count: integer. Rows in this session other than this one. Present only on the root of a collapsed session (group_sessions responses), and absent for a session with a single matching row.
- session_total_cost: number. Cost summed over the whole session, this row included, under the same filters as the listing. Present only on the root of a collapsed session (group_sessions responses), and absent for a session with a single matching row or when the total is zero.
