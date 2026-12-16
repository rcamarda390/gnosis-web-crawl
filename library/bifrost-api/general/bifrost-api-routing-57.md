---
title: "Routing: POST /api/routing/model-routers/{router_id}/phrases: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/routing/model-routers/{router_id}/phrases: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-56.md
  - by-subject/bifrost-api/general/bifrost-api-routing-58.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/routing/model-routers/{router_id}/phrases: request body.

## POST /api/routing/model-routers/{router_id}/phrases: request body

Required: yes.

Content type: application/json. Schema: object

- phrases: object, required. Phrases by tier, keyed SIMPLE, MEDIUM or COMPLEX; the gateway also accepts these keys in any case. A phrase is compared as the bank compares phrases, ignoring case and runs of whitespace.
  - SIMPLE: array of string
  - MEDIUM: array of string
  - COMPLEX: array of string
- suggestion_ids: array of string. The suggestions the phrases came from. Each must be the router's and open; once the phrases are saved they are marked accepted where they still can be (see accepted in the response).

## POST /api/routing/model-routers/{router_id}/phrases: responses

Response 200: Phrases added and the router served

Content type: application/json. Schema: object and object

- added: object, map of string to array of string. The phrases added, by tier.
- skipped: array of object. Phrases left out because their tier already holds them.
  - tier: string. One of: SIMPLE, MEDIUM, COMPLEX
  - text: string
- router: ModelRouter. A model router - an id, a name and a description beside the same settings as ComplexityAnalyzerConfig, sent and returned at the top level; its phrase suggestions, which only model routers make; the model each tier gets; and the routing that decides which requests it takes. Routers are separate from the complexity analyzer config, which routing rules read complexity_tier from. The cross-field rules of ComplexityAnalyzerConfig apply, and the suggestion rules below.
  - id: string. Stable router id; generated when omitted on create. defaults is reserved, since it names the endpoint that serves a new router's defaults.
  - name: string, required. Display name, unique across routers.
  - description: string
  - tier_boundaries: object. Deprecated score thresholds for the retired lexical complexity classifier. This block is optional and ignored by semantic classification, but remains accepted for backward compatibility. When supplied, values must satisfy 0 < simple_medium < medium_complex < 1.. Deprecated
    - simple_medium: number, required. Deprecated score boundary between SIMPLE and MEDIUM tiers (ignored by semantic classification). Deprecated
    - medium_complex: number, required. Deprecated score boundary between MEDIUM and COMPLEX tiers (ignored by semantic classification). Deprecated
