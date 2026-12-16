---
title: "Routing: POST /api/routing/model-routers/{router_id}/phrases: responses (cont. 7)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/routing/model-routers/{router_id}/phrases: responses (cont. 7)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-60.md
  - by-subject/bifrost-api/general/bifrost-api-routing-62.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/routing/model-routers/{router_id}/phrases: responses (cont. 7).

## POST /api/routing/model-routers/{router_id}/phrases: responses (cont. 7)

      - criteria: object. decision only: each tier's definition, signals and examples, sent as written as that tier's choice. A tier left out is generated from the router (its decision definitions and signals, its own phrases as examples). The generated criteria are served as suggestion_default_tier_criteria.
  - targets: array of ModelRouterTarget. The model each tier gets. Returned with the router; set with PUT /api/routing/model-routers/{router_id}/targets. Ignored in a create or update body.
    - tier: string, required. One of: SIMPLE, MEDIUM, COMPLEX
    - provider: string or null. Target provider (omit to keep the request's provider). Moving to another provider clears a key the routing rules pinned.
    - model: string or null. Target model (omit to keep the request's model)
    - key_id: string or null. UUID of the API key to pin for this target
    - weight: number (double), required. Probability weight within the tier; the weights of a tier sum to 1.
    - fallbacks: array of one of: string, object. Fallback chain used when this target is chosen. A non-empty list replaces the request's chain; omit it or send [] to keep the chain the routing rules set.
    - variant 1: object
      - provider: string, required
    - variant 2: object
      - model: string, required
  - routing: ModelRouterRouting. Which requests the router takes. Always returned. Optional on create, where omitting it starts the router off, global, with the priority after the last global router. Ignored in an update body; set it with PUT /api/routing/model-routers/{router_id}/routing.
    - enabled: boolean. Whether the router takes requests.. Default: false
    - scope: string. Scope level. The team, customer or virtual key named by scope_id must exist (400 otherwise); a user scope_id is not checked.. One of: global, team, customer, virtual_key, user. Default: "global"
    - scope_id: string or null. ID of the scope's entity. Required when scope is not global; dropped for global.

## POST /api/routing/model-routers/{router_id}/phrases: responses (cont. 8)

    - cel_expression: string. Optional CEL condition over the request as the routing rules left it. Empty takes every request in the scope. A condition of model == "<name>" lets apps ask for the router by that model name. Cannot use complexity_tier, which the router decides once it takes the request.
    - query: object or null. Visual condition builder state (react-querybuilder combinator and rules). Not evaluated; cel_expression is.
    - priority: integer. Order within the scope; lower is tried first. Unique within the same scope and scope_id among model routers, separate from routing rule priorities; a duplicate returns 409.. Default: 0
- accepted: array of string. Only the suggestions actually marked accepted. One a run superseded while the phrases were saved, or whose status could not be written, is left out; the phrases stay saved either way.

Response 400: No phrases, an empty or too-long phrase, an unknown tier, a tier given twice, a phrase another tier already holds, or a bank past its phrase limit. Schema: BifrostError

Response 404: The router, or a suggestion named, does not exist. Schema: BifrostError

Response 409: A suggestion named is not open, or the stored router is one this version cannot read. Schema: BifrostError

Response 500: The suggestions named could not be read, the save failed, or the phrases were saved but the router could not be served; a retry saves nothing more and reaches the reload again. Schema: BifrostError

Response 503: suggestion_ids were sent while phrase suggestions are unavailable (no routing plugin or log store). Schema: BifrostError

## POST /api/routing/model-routers/{router_id}/reset

Reset a model router

Restores the router's reference phrases to the built-in defaults and hot-reloads it. Its name, classifier, targets, routing and other settings are kept.

Operation ID: resetModelRouter. Auth: ManagementBearerAuth or BasicAuth.
