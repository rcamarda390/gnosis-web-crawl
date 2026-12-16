---
title: "Logging: GET /api/logs/filterdata: responses (cont. 25)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/filterdata: responses (cont. 25)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-25.md
  - by-subject/bifrost-api/general/bifrost-api-logging-27.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/filterdata: responses (cont. 25).

## GET /api/logs/filterdata: responses (cont. 25)

  - chain_rule: boolean. When true, a match does not end evaluation: the rule's resolved provider and model become the new context and every rule is evaluated again from the top. Each rule fires at most once per request, up to the chain's maximum depth (default 10).
  - cel_expression: string. CEL (Common Expression Language) expression for matching
  - targets: array of object. Weighted routing targets; weights must sum to 1; target is selected probabilistically at request time
    - provider: string or null. Target provider (omit or empty to use the incoming request provider)
    - model: string or null. Target model (omit or empty to use the incoming request model)
    - key_id: string or null. UUID of the API key to pin for this target (omit for load-balanced key selection)
    - weight: number (double), required. Probability weight for this target (must be > 0; all target weights in a rule must sum to 1, e.g. 0.7 + 0.3 = 1.0)
    - ttft_timeout_ms: integer or null. Time-to-first-token (TTFT) deadline in milliseconds for streaming requests routed to this target. An attempt with no first token in time is cut off and the next fallback runs; the last attempt is never cut off. 0 or omitted disables it.
  - fallbacks: array of one of: string, object. Ordered fallback chain, tried after the selected target fails
    - variant 2: object
      - provider: string, required. Fallback provider
      - model: string or null. Fallback model (omit or empty to use the incoming request model)
      - key_id: string or null. UUID of the API key to pin for this fallback (omit for load-balanced key selection). A fallback whose pinned key is missing from the provider's pool is skipped.
  - scope: string. Scope level for the rule. Scopes are evaluated in the order virtual_key, user, team, customer, global. The user scope can be set through the API and UI only; config.json does not support it.. One of: global, team, customer, virtual_key, user

## GET /api/logs/filterdata: responses (cont. 26)

  - scope_id: string or null. ID of the team, customer, virtual key or user the rule is scoped to; null for global scope
  - priority: integer. Priority for rule evaluation (lower number = higher priority). Unique within a scope and scope_id.
  - query: object or null. Visual rule tree structure from query builder
  - created_at: string (date-time)
  - updated_at: string (date-time)
  - variant 1: object. Global scope routing rule
    - scope: string, required. One of: global
  - variant 2: object. Scoped routing rule (requires scope_id)
    - scope: string, required. One of: team, customer, virtual_key, user
    - scope_id: string, required
- routing_engines: array of string. Available routing engine types (governance, routing-rule, loadbalancing, model-catalog, circuit-breaker, session-affinity, core)
- tool_call_names: array of string. Function names that logged responses have called, for the tool calls filter. Read from the persisted tool_call_names metadata, so it stays available when message content is not logged or is offloaded in hybrid storage mode.
- projects: array of object. Governance projects that appear in the logs, for the projects dimension. Only projects whose rows carry a name are listed.
  - id: string
  - name: string
- topics: array of object. Warp topics with a request the caller may see in the last 30 days, largest first, for the topics dimension. Empty when Warp has no topics, and narrowed by q against the topic's name.
  - id: string
  - name: string

Response 500: Internal server error. Schema: BifrostError

## GET /api/logs/histogram

Get request count histogram

Returns time-bucketed request counts. Bucket size is auto-calculated from the time range.

Operation ID: getLogsHistogram. Auth: ManagementBearerAuth or BasicAuth.
