---
title: "Routing: PUT /api/governance/routing-rules/{rule_id}: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: PUT /api/governance/routing-rules/{rule_id}: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-14.md
  - by-subject/bifrost-api/general/bifrost-api-routing-16.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: PUT /api/governance/routing-rules/{rule_id}: request body.

## PUT /api/governance/routing-rules/{rule_id}: request body

Required: yes.

Content type: application/json. Schema: UpdateRoutingRuleRequest
Request to update a routing rule (all fields optional; providing targets replaces all existing targets)

- name: string. New name. An empty string is ignored.
- description: string
- enabled: boolean
- chain_rule: boolean. When true, a match does not end evaluation: the rule's resolved provider and model become the new context and every rule is evaluated again from the top. Each rule fires at most once per request, up to the chain's maximum depth (default 10).
- cel_expression: string
- targets: array of object. Replaces all existing targets when provided; weights must sum to 1
  - provider: string or null. Target provider (omit or empty to use the incoming request provider)
  - model: string or null. Target model (omit or empty to use the incoming request model)
  - key_id: string or null. UUID of the API key to pin for this target (omit for load-balanced key selection)
  - weight: number (double), required. Probability weight for this target (must be > 0; all target weights in a rule must sum to 1, e.g. 0.7 + 0.3 = 1.0)
  - ttft_timeout_ms: integer or null. Time-to-first-token (TTFT) deadline in milliseconds for streaming requests routed to this target. An attempt with no first token in time is cut off and the next fallback runs; the last attempt is never cut off. 0 or omitted disables it.
- fallbacks: array of one of: string, object. Replaces the fallback chain when provided; send an empty array to clear it.
  - variant 2: object
    - provider: string, required. Fallback provider
    - model: string or null. Fallback model (omit or empty to use the incoming request model)
    - key_id: string or null. UUID of the API key to pin for this fallback (omit for load-balanced key selection). A fallback whose pinned key is missing from the provider's pool is skipped.
- priority: integer. Must stay unique within the rule's scope and scope_id; a conflict returns 409.

## PUT /api/governance/routing-rules/{rule_id}: request body (cont. 1)

- scope: string. Moves the rule to another scope. An empty string is ignored. A scope other than global needs a scope_id, sent here or already stored; global clears scope_id.. One of: global, team, customer, virtual_key, user
- scope_id: string or null. New scope ID, checked against the scope when scope or scope_id is sent.
- query: object or null

## PUT /api/governance/routing-rules/{rule_id}: responses

Response 200: Routing rule updated successfully

Content type: application/json. Schema: RoutingRuleResponse
Response containing created/updated routing rule
