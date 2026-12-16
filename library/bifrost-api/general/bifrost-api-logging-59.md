---
title: "Logging: POST /api/logs/recalculate-cost: request body (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: POST /api/logs/recalculate-cost: request body (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-58.md
  - by-subject/bifrost-api/general/bifrost-api-logging-60.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: POST /api/logs/recalculate-cost: request body (cont. 1).

## POST /api/logs/recalculate-cost: request body (cont. 1)

- filters: object and object
  - project_ids: array of string. Governance projects to narrow to. A request is scoped to at most one project, so this filter selects rows rather than intersecting sets.
  - topic_ids: array of string. Warp topics to narrow to, by the ids Warp's list_topics reports: the requests filed under any of them. A topic merged into one of these counts as it.
  - providers: array of string
  - models: array of string
  - status: array of string
  - objects: array of string
  - selected_key_ids: array of string
  - virtual_key_ids: array of string
  - routing_rule_ids: array of string
  - routing_engine_used: array of string. Filter by routing engine (governance, routing-rule, loadbalancing, model-catalog, circuit-breaker, session-affinity, core)
  - start_time: string (date-time)
  - end_time: string (date-time)
  - min_latency: number
  - max_latency: number
  - min_tokens: integer
  - max_tokens: integer
  - min_cost: number
  - max_cost: number
  - missing_cost_only: boolean
  - content_search: string
  - aliases: array of string
  - stop_reasons: array of string
  - tool_call_names: array of string. Requests whose response called any of these function names
  - parent_request_id: string
  - request_id: string. Exact match on the log ID (the request ID); time-range filters are skipped when set
  - team_ids: array of string
  - customer_ids: array of string
  - user_ids: array of string
  - business_unit_ids: array of string
  - complexity_tiers: array of string. Routing complexity tiers (SIMPLE, MEDIUM, COMPLEX)
  - complexity_mechanisms: array of string. Complexity decision mechanisms (semantic, decision, llm, session, skipped)
  - agent_names: array of string
  - session_id: string
  - agent_correlation_id: string
  - apps: array of string
  - user_agents: array of string
  - cache_hit_types: array of string. Local-cache hit types (direct, semantic)
  - guardrail_outcomes: array of string

## POST /api/logs/recalculate-cost: request body (cont. 2)

  - guardrail_actions: array of string. What a guardrail did on one recorded match; the guardrail rule, profile and phase filters must hold on that same match
  - guardrail_rule_ids: array of string
  - guardrail_profile_ids: array of string
  - guardrail_phases: array of string
  - error_types: array of string
  - error_codes: array of string
  - status_codes: array of integer
  - metadata_filters: object, map of string to string. Exact-match filters on custom log metadata, keyed by metadata key
  - period: string. Time window resolved when the job is created; it takes precedence over start_time and end_time. Sliding periods (1h to 30d) end now. Calendar periods start at midnight of the current day, week (Monday) or month in timezone. An unrecognized value is rejected with 400.. One of: 1h, 6h, 24h, 7d, 30d, today, this_week, this_month
  - timezone: string. IANA timezone that calendar periods are measured in. Empty or unknown values fall back to UTC. Ignored for sliding periods.
