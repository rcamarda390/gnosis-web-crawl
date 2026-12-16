---
title: "Logging: GET /api/logs/dashboard: parameters (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/dashboard: parameters (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-9.md
  - by-subject/bifrost-api/general/bifrost-api-logging-11.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/dashboard: parameters (cont. 2).

## GET /api/logs/dashboard: parameters (cont. 2)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| apps | query | no | string | Detected client apps to filter by. Send a JSON array of strings or a comma-separated list. |
| agent_names | query | no | string | Comma-separated list of registered agent names whose context IDs correlate the matching logs |
| agent_correlation_id | query | no | string | Exact caller-supplied agent correlation ID (the x-bf-agent-correlation-id request header) |
| complexity_tiers | query | no | string | Comma-separated list of routing complexity tiers to filter by (SIMPLE, MEDIUM, COMPLEX, or the legacy REASONING tier recorded on historical rows before it was merged into COMPLEX) |
| complexity_mechanisms | query | no | string | Comma-separated list of complexity decision mechanisms to filter by (semantic, decision, llm, session, or skipped) |
| guardrail_outcomes | query | no | string | Comma-separated list of guardrail outcomes to filter by. blocked matches requests a guardrail intervened on; detected matches detect-only guardrail matches. Several values are OR-ed together. |
| guardrail_actions | query | no | string | Comma-separated list of guardrail match actions to filter by: blocked, redacted (content masked or rewritten), detected (flagged, request continued) or monitored (matched but not enforced). Several values are OR-ed together. guardrail_rule_ids, guardrail_profile_ids and guardrail_phases must hold on the same recorded match. |
| guardrail_rule_ids | query | no | string | Comma-separated list of guardrail rule IDs a recorded guardrail match must name |
| guardrail_profile_ids | query | no | string | Comma-separated list of guardrail profile IDs a recorded guardrail match must name |
| guardrail_phases | query | no | string | Comma-separated list of phases (input, output) a recorded guardrail match must be in |
| llm_request_ids | query | no | string | Comma-separated list of LLM request IDs to filter by |

## GET /api/logs/dashboard: parameters (cont. 3)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| device_ids | query | no | string | Comma-separated list of device IDs to filter by |
| metadata_<key> | query | no | string | Filter on custom log metadata. Replace <key> with the metadata key, for example metadata_team=search. Repeat with different keys to require all of them; the value must match exactly. Keys may use letters, digits, ., _ and -, up to 256 characters; other keys are ignored. List the keys in use with GET /api/logs/filterdata?dimensions=metadata_keys. |
| content_search | query | no | string | Search in request/response content |
| request_id | query | no | string | Exact lookup on a log ID (which is the request ID). Takes precedence over the time range — start_time/end_time/period are ignored when it is set. roots_only is ignored too, so an ID naming a fallback child returns that child rather than collapsing it into its root. |
| tool_names | query | no | string | Comma-separated list of MCP tool names to filter the MCP section by |
| server_labels | query | no | string | Comma-separated list of MCP server labels to filter the MCP section by |
| limit | query | no | integer | Maximum number of ranked rows to return. Defaults to 100. Ignored when all=true. Default: 100 |
| all | query | no | boolean | When true, returns every ranked entity with no row cap. Intended for exports (CSV / PDF), which must not be truncated. Default: false |
| group_by | query | no | string | How models are grouped. model_provider is the default grouping. model merges usage across providers by canonical model name (from the key alias config), falling back to the wire model. One of: model_provider, model Default: "model_provider" |

## GET /api/logs/dashboard: responses

Response 200: Dashboard data retrieved successfully

Content type: application/json. Schema: object
Consolidated payload containing every metric shown on the workspace dashboard. Each section mirrors the response of its dedicated endpoint, so consumers can integrate a single call instead of orchestrating many.
