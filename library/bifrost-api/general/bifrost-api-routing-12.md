---
title: "Routing: POST /api/governance/routing-rules: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/governance/routing-rules: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-11.md
  - by-subject/bifrost-api/general/bifrost-api-routing-13.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/governance/routing-rules: request body.

## POST /api/governance/routing-rules: request body

Required: yes.

Content type: application/json. Schema: CreateRoutingRuleRequest
Request to create a routing rule

- name: string, required. Name of the routing rule
- description: string. Optional description
- enabled: boolean. Whether the rule is enabled. Default: true
- chain_rule: boolean. When true, a match does not end evaluation: the rule's resolved provider and model become the new context and every rule is evaluated again from the top. Each rule fires at most once per request, up to the chain's maximum depth (default 10).. Default: false
- cel_expression: string. CEL expression for matching. Empty or omitted matches every request.
- targets: array of object, required. Weighted routing targets; weights must sum to 1; target is selected probabilistically at request time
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

## POST /api/governance/routing-rules: request body (cont. 1)

- scope: string. Scope level for the rule. The team, customer or virtual key named by scope_id must exist (400 otherwise); a user scope_id is not checked.. One of: global, team, customer, virtual_key, user. Default: "global"
- scope_id: string or null. ID for the scope. Required when scope is not global; stored as null for global.
- priority: integer. Priority for rule evaluation (lower number = higher priority). Must be unique within the same scope and scope_id; a duplicate returns 409.. Default: 0
- query: object or null. Visual rule tree structure
- variant 1: object. Global scope routing rule (scope omitted or global)
  - scope: string. One of: global
- variant 2: object. Scoped routing rule (requires scope_id)
  - scope: string, required. One of: team, customer, virtual_key, user
  - scope_id: string, required

## POST /api/governance/routing-rules: responses

Response 200: Routing rule created successfully

Content type: application/json. Schema: RoutingRuleResponse
Response containing created/updated routing rule
