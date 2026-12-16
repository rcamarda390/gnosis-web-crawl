---
title: "Routing: DELETE /api/governance/routing-rules/{rule_id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: DELETE /api/governance/routing-rules/{rule_id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-16.md
  - by-subject/bifrost-api/general/bifrost-api-routing-18.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: DELETE /api/governance/routing-rules/{rule_id}.

## DELETE /api/governance/routing-rules/{rule_id}

Delete routing rule (deprecated path)

Deletes a routing rule.

Operation ID: deleteRoutingRuleLegacy. Auth: ManagementBearerAuth or BasicAuth. Deprecated.

### DELETE /api/governance/routing-rules/{rule_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| rule_id | path | yes | string | Routing rule ID |

### DELETE /api/governance/routing-rules/{rule_id}: responses

Response 200: Routing rule deleted successfully

Content type: application/json. Schema: MessageResponse
Simple message response

- message: string

Response 404: Routing rule not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/routing/complexity-analyzer-config

Get complexity analyzer config

Returns the full complexity analyzer runtime config, including the selected classifier, semantic embedding and decision-model settings, optional LLM classifier settings, and per-tier reference phrase lists. Returns built-in defaults if none have been configured.

Operation ID: getComplexityAnalyzerConfig. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/routing/complexity-analyzer-config: responses

Response 200: Complexity analyzer config retrieved successfully

Content type: application/json. Schema: any and any and any
Full runtime configuration for complexity routing analysis.

## GET /api/routing/complexity-analyzer-config: responses (cont. 1)

- tier_boundaries: object. Deprecated score thresholds for the retired lexical complexity classifier. This block is optional and ignored by semantic classification, but remains accepted for backward compatibility. When supplied, values must satisfy 0 < simple_medium < medium_complex < 1.. Deprecated
  - simple_medium: number, required. Deprecated score boundary between SIMPLE and MEDIUM tiers (ignored by semantic classification). Deprecated
  - medium_complex: number, required. Deprecated score boundary between MEDIUM and COMPLEX tiers (ignored by semantic classification). Deprecated
- keywords: object, required. Reference phrases for semantic complexity classification, one list per tier. Each request is embedded and takes the tier of its nearest phrase. Entries should be whole example prompts rather than individual keywords. Each phrase is limited to 2000 characters, the normalized lists may contain at most 750 phrases combined, and the same phrase cannot appear in two tiers. The field names predate semantic classification and are kept for backward compatibility.
  - simple_keywords: array of string, required. Reference phrases for the SIMPLE tier (50 built-in defaults)
  - medium_keywords: array of string, required. Reference phrases for the MEDIUM tier (50 built-in defaults)
  - complex_keywords: array of string, required. Reference phrases for the COMPLEX tier (50 built-in defaults)
- classifier: string. Primary complexity classifier; omitted configuration keeps the semantic default. llm classifies with the model in the llm block.. One of: semantic, decision, llm. Default: "semantic"
- semantic: object. Embedding configuration for semantic complexity classification. When absent, no complexity tier is published and rules referencing complexity_tier fall through. The provider must have an enabled key.
  - provider: string, required. Provider used for embedding calls (must have an enabled key)
