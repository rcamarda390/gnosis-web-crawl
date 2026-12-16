---
title: "Routing: POST /api/governance/complexity-analyzer-config/reset: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/governance/complexity-analyzer-config/reset: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-9.md
  - by-subject/bifrost-api/general/bifrost-api-routing-11.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/governance/complexity-analyzer-config/reset: responses (cont. 4).

## POST /api/governance/complexity-analyzer-config/reset: responses (cont. 4)

- llm: object. Chat-completion (LLM) classifier settings. Used as the primary classifier when classifier is llm, and as the fallback when semantic.fallback selects llm, where it runs only after semantic classification produces no tier. Otherwise the block is kept but not used. Tier names (SIMPLE, MEDIUM, COMPLEX) and the response format are fixed: the gateway always appends a non-editable reinforcement stating them.
  - provider: string, required. Provider used to run the classification chat completion (must have an enabled key)
  - model: string, required. Chat model asked to name the tier. Every classification it makes waits on one completion from this model, so pick a small, fast one.
  - timeout: one of: string, number. Per-request classification timeout. Accepts a duration string ("2s") or milliseconds as a number. Default 4s. On timeout no complexity tier is published and the request is recorded as skipped.
  - prompt: string. Replaces the shipped classification guidance (max 4000 characters); empty means the shipped guidance is used. The tier-name and response-format reinforcement is appended by the gateway either way and cannot be edited.
  - message_history_count: integer. How many of the most recent user messages are given to the classifier, oldest first (default 1, the latest message only). Only user turns count; system prompts and assistant replies are never sent.
  - count_toward_budgets: boolean. Whether classification completion cost counts toward virtual-key budgets (record-only, never enforced; default false)
- session: object. Session-aware complexity routing. When enabled and a supported session identity is present, Bifrost retains the highest tier observed across normally sequential turns for 24 hours of inactivity. It uses the configured primary classifier and is independent of provider session stickiness.
  - enabled: boolean, required. Enable monotonic session tier retention; default is false.

## POST /api/governance/complexity-analyzer-config/reset: responses (cont. 5)

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## GET /api/governance/routing-rules

List routing rules (deprecated path)

Returns a list of all routing rules configured for intelligent request routing across providers.

Operation ID: listRoutingRulesLegacy. Auth: ManagementBearerAuth or BasicAuth. Deprecated.

## GET /api/governance/routing-rules: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| scope | query | no | string | Filter by scope. Returns only enabled rules in that scope and ignores limit, offset and search. A scope other than global needs scope_id. One of: global, team, customer, virtual_key, user |
| scope_id | query | no | string | Filter by scope ID. Required with a scope other than global. |
| limit | query | no | integer | Page size, 0 to 100 (default 25). Values above 100 are clamped to 100 without an error, and 0 uses the default, so read limit back from the response. Page with offset until offset >= total_count. Sending limit, offset or search returns one page; without them every rule is returned. Ignored when scope is set. Default: 25 |
| offset | query | no | integer | Number of rules to skip. Default: 0 |
| search | query | no | string | Case-insensitive match against the rule's name or CEL expression. |

## GET /api/governance/routing-rules: responses

Response 200: Successful response

Content type: application/json. Schema: ListRoutingRulesResponse
Response containing list of routing rules
