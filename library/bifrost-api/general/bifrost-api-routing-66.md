---
title: "Routing: POST /api/routing/model-routers/{router_id}/reset: responses (cont. 8)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/routing/model-routers/{router_id}/reset: responses (cont. 8)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-65.md
  - by-subject/bifrost-api/general/bifrost-api-routing-67.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/routing/model-routers/{router_id}/reset: responses (cont. 8).

## POST /api/routing/model-routers/{router_id}/reset: responses (cont. 8)

  - fallbacks: array of one of: string, object. Fallback chain used when this target is chosen. A non-empty list replaces the request's chain; omit it or send [] to keep the chain the routing rules set.
    - variant 2: object
      - provider: string, required. Fallback provider
      - model: string or null. Fallback model (omit or empty to use the incoming request model)
      - key_id: string or null. UUID of the API key to pin for this fallback (omit for load-balanced key selection). A fallback whose pinned key is missing from the provider's pool is skipped.
  - variant 1: object
    - provider: string, required
  - variant 2: object
    - model: string, required
- routing: ModelRouterRouting. Which requests the router takes. Always returned. Optional on create, where omitting it starts the router off, global, with the priority after the last global router. Ignored in an update body; set it with PUT /api/routing/model-routers/{router_id}/routing.
  - enabled: boolean. Whether the router takes requests.. Default: false
  - scope: string. Scope level. The team, customer or virtual key named by scope_id must exist (400 otherwise); a user scope_id is not checked.. One of: global, team, customer, virtual_key, user. Default: "global"
  - scope_id: string or null. ID of the scope's entity. Required when scope is not global; dropped for global.
  - cel_expression: string. Optional CEL condition over the request as the routing rules left it. Empty takes every request in the scope. A condition of model == "<name>" lets apps ask for the router by that model name. Cannot use complexity_tier, which the router decides once it takes the request.
  - query: object or null. Visual condition builder state (react-querybuilder combinator and rules). Not evaluated; cel_expression is.

## POST /api/routing/model-routers/{router_id}/reset: responses (cont. 9)

  - priority: integer. Order within the scope; lower is tried first. Unique within the same scope and scope_id among model routers, separate from routing rule priorities; a duplicate returns 409.. Default: 0

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## PUT /api/routing/model-routers/{router_id}/routing

Update a model router's routing

Changes which requests the router takes: whether it is on, its scope, its condition and its priority within the scope. Each field the body sends replaces the stored value and an omitted field keeps it, as in a routing rule update, so {"enabled": false} turns the router off and leaves the rest as it is. A cel_expression sent without query clears the stored builder state, which described the old condition. Unknown fields are refused with 400. Routers are tried after the routing rules, on the request as the routing rules left it: narrowest scope first (virtual key, user, team, customer, global), by priority within a scope. The first enabled router whose condition holds classifies the request as SIMPLE, MEDIUM or COMPLEX, and its target for that tier replaces the provider and model; no other router is tried. A condition of model == "<name>" lets apps ask for the router by that model name. The condition cannot use complexity_tier. Priorities are unique within a scope among model routers, separate from routing rule priorities. The router's classifier and targets are left as they are.

Operation ID: setModelRouterRouting. Auth: ManagementBearerAuth or BasicAuth.

## PUT /api/routing/model-routers/{router_id}/routing: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| router_id | path | yes | string | Model router id. |
