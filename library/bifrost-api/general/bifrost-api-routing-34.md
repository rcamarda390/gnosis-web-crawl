---
title: "Routing: GET /api/routing/model-routers: responses (cont. 7)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: GET /api/routing/model-routers: responses (cont. 7)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-33.md
  - by-subject/bifrost-api/general/bifrost-api-routing-35.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: GET /api/routing/model-routers: responses (cont. 7).

## GET /api/routing/model-routers: responses (cont. 7)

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
    - priority: integer. Order within the scope; lower is tried first. Unique within the same scope and scope_id among model routers, separate from routing rule priorities; a duplicate returns 409.. Default: 0
- count: integer

Response 500: Internal server error. Schema: BifrostError

## POST /api/routing/model-routers

Create a model router

Creates a named model router and starts serving it. An omitted id is generated. Targets in the body are ignored; set them with PUT /api/routing/model-routers/{router_id}/targets. Routing is optional and checked as on PUT /api/routing/model-routers/{router_id}/routing; without it the router starts off, global, with the priority after the last global router. A priority another router in the same scope has is 409.

Operation ID: createModelRouter. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/routing/model-routers: request body

Required: yes.

Content type: application/json. Schema: ModelRouter
A model router - an id, a name and a description beside the same settings as ComplexityAnalyzerConfig, sent and returned at the top level; its phrase suggestions, which only model routers make; the model each tier gets; and the routing that decides which requests it takes. Routers are separate from the complexity analyzer config, which routing rules read complexity_tier from. The cross-field rules of ComplexityAnalyzerConfig apply, and the suggestion rules below.
