---
title: "Routing: POST /api/governance/routing-rules: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/governance/routing-rules: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-12.md
  - by-subject/bifrost-api/general/bifrost-api-routing-14.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/governance/routing-rules: responses (cont. 1).

## POST /api/governance/routing-rules: responses (cont. 1)

- message: string
- rule: RoutingRule. CEL-based routing rule for intelligent request routing
  - id: string. Unique identifier for the routing rule
  - config_hash: string. Hash of the config.json entry the rule was last synced from. Empty for rules created through the API.
  - name: string. Name of the routing rule
  - description: string. Description of what the rule does
  - enabled: boolean. Whether the rule is enabled and active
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

## POST /api/governance/routing-rules: responses (cont. 2)

      - key_id: string or null. UUID of the API key to pin for this fallback (omit for load-balanced key selection). A fallback whose pinned key is missing from the provider's pool is skipped.
  - scope: string. Scope level for the rule. Scopes are evaluated in the order virtual_key, user, team, customer, global. The user scope can be set through the API and UI only; config.json does not support it.. One of: global, team, customer, virtual_key, user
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

Response 400: Bad request. Schema: BifrostError

Response 409: Another rule in the same scope and scope_id already uses this priority, for example routing rule with priority 5 already exists for scope 'global'; use a different priority, or already has this name.. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/governance/routing-rules/{rule_id}

Get routing rule (deprecated path)

Returns a specific routing rule by ID.

Operation ID: getRoutingRuleLegacy. Auth: ManagementBearerAuth or BasicAuth. Deprecated.

## GET /api/governance/routing-rules/{rule_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| rule_id | path | yes | string | Routing rule ID |

## GET /api/governance/routing-rules/{rule_id}: responses

Response 200: Successful response

Content type: application/json. Schema: object
