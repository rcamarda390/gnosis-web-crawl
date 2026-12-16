---
title: "Routing: PUT /api/routing/model-routers/{router_id}/targets: responses (cont. 8)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: PUT /api/routing/model-routers/{router_id}/targets: responses (cont. 8)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-87.md
  - by-subject/bifrost-api/general/bifrost-api-routing-89.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: PUT /api/routing/model-routers/{router_id}/targets: responses (cont. 8).

## PUT /api/routing/model-routers/{router_id}/targets: responses (cont. 8)

  - scope_id: string or null. ID of the scope's entity. Required when scope is not global; dropped for global.
  - cel_expression: string. Optional CEL condition over the request as the routing rules left it. Empty takes every request in the scope. A condition of model == "<name>" lets apps ask for the router by that model name. Cannot use complexity_tier, which the router decides once it takes the request.
  - query: object or null. Visual condition builder state (react-querybuilder combinator and rules). Not evaluated; cel_expression is.
  - priority: integer. Order within the scope; lower is tried first. Unique within the same scope and scope_id among model routers, separate from routing rule priorities; a duplicate returns 409.. Default: 0

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/routing/rules

List routing rules

Returns a list of all routing rules configured for intelligent request routing across providers.

Operation ID: listRoutingRules. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/routing/rules: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| scope | query | no | string | Filter by scope. Returns only enabled rules in that scope and ignores limit, offset and search. A scope other than global needs scope_id. One of: global, team, customer, virtual_key, user |
| scope_id | query | no | string | Filter by scope ID. Required with a scope other than global. |
| limit | query | no | integer | Page size, 0 to 100 (default 25). Values above 100 are clamped to 100 without an error, and 0 uses the default, so read limit back from the response. Page with offset until offset >= total_count. Sending limit, offset or search returns one page; without them every rule is returned. Ignored when scope is set. Default: 25 |
| offset | query | no | integer | Number of rules to skip. Default: 0 |
| search | query | no | string | Case-insensitive match against the rule's name or CEL expression. |

## GET /api/routing/rules: responses

Response 200: Successful response

Content type: application/json. Schema: ListRoutingRulesResponse
Response containing list of routing rules
