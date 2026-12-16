---
title: "Logging: GET /api/logs/stats: parameters (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/stats: parameters (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-68.md
  - by-subject/bifrost-api/general/bifrost-api-logging-70.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/stats: parameters (cont. 1).

## GET /api/logs/stats: parameters (cont. 1)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| model_router_ids | query | no | string | Comma-separated list of model router IDs. Matches requests a model router took. |
| session_id | query | no | string | Exact Bifrost session ID used for key stickiness and request correlation |
| start_time | query | no | string (date-time) | Start time filter (RFC3339 format) |
| end_time | query | no | string (date-time) | End time filter (RFC3339 format) |
| period | query | no | string | Time window resolved server-side; takes precedence over start_time and end_time. Sliding periods (1h, 6h, 24h, 7d, 30d) end now. Calendar periods (today, this_week, this_month) start at midnight of the current day, week (Monday) or month in timezone. One of: 1h, 6h, 24h, 7d, 30d, today, this_week, this_month |
| timezone | query | no | string | IANA timezone that calendar periods are measured in (e.g. America/New_York). Empty or unknown values fall back to UTC. Ignored for sliding periods. |
| min_latency | query | no | number | Minimum latency filter |
| max_latency | query | no | number | Maximum latency filter |
| min_tokens | query | no | integer | Minimum tokens filter |
| max_tokens | query | no | integer | Maximum tokens filter |
| min_cost | query | no | number | Minimum cost filter |
| max_cost | query | no | number | Maximum cost filter |
| missing_cost_only | query | no | boolean | Only show logs with missing cost |
| aliases | query | no | string | Comma-separated list of model aliases to filter by |
| parent_request_id | query | no | string | Parent request ID to filter by |
| team_ids | query | no | string | Comma-separated list of team IDs to filter by |
| customer_ids | query | no | string | Comma-separated list of customer IDs to filter by |
| user_ids | query | no | string | Comma-separated list of user IDs to filter by |
| business_unit_ids | query | no | string | Comma-separated list of business unit IDs to filter by |

## GET /api/logs/stats: parameters (cont. 2)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| stop_reasons | query | no | string | Comma-separated list of stop reasons to filter by |
| user_agents | query | no | string | Raw User-Agent strings to filter by. Send a JSON array (for example ["Mozilla/5.0 (X11; Linux x86_64) KHTML, like Gecko"]) so values containing commas survive intact; a plain comma-separated list is also accepted. |
| apps | query | no | string | Detected client apps to filter by. Send a JSON array of strings or a comma-separated list. |
| agent_names | query | no | string | Comma-separated list of registered agent names whose context IDs correlate the matching logs |
| agent_correlation_id | query | no | string | Exact caller-supplied agent correlation ID (the x-bf-agent-correlation-id request header) |
| cache_hit_types | query | no | string | Comma-separated list of cache hit types to filter by |
| guardrail_outcomes | query | no | string | Comma-separated list of guardrail outcomes to filter by. blocked matches requests a guardrail intervened on; detected matches detect-only guardrail matches. Several values are OR-ed together. |
| guardrail_actions | query | no | string | Comma-separated list of guardrail match actions to filter by: blocked, redacted (content masked or rewritten), detected (flagged, request continued) or monitored (matched but not enforced). Several values are OR-ed together. guardrail_rule_ids, guardrail_profile_ids and guardrail_phases must hold on the same recorded match. |
| guardrail_rule_ids | query | no | string | Comma-separated list of guardrail rule IDs a recorded guardrail match must name |
| guardrail_profile_ids | query | no | string | Comma-separated list of guardrail profile IDs a recorded guardrail match must name |
| guardrail_phases | query | no | string | Comma-separated list of phases (input, output) a recorded guardrail match must be in |
