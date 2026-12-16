---
title: "Routing: POST /api/governance/complexity-analyzer-config/reset"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/governance/complexity-analyzer-config/reset."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-7.md
  - by-subject/bifrost-api/general/bifrost-api-routing-9.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/governance/complexity-analyzer-config/reset.

## POST /api/governance/complexity-analyzer-config/reset

Reset complexity analyzer config (deprecated path)

Restores the built-in reference phrase lists and hot-reloads the routing plugin. The selected classifier, decision-model settings, semantic and LLM configuration, and session settings are preserved.

Operation ID: resetComplexityAnalyzerConfigLegacy. Auth: ManagementBearerAuth or BasicAuth. Deprecated.

## POST /api/governance/complexity-analyzer-config/reset: responses

Response 200: Complexity analyzer config reset successfully

Content type: application/json. Schema: any and any and any
Full runtime configuration for complexity routing analysis.

## POST /api/governance/complexity-analyzer-config/reset: responses (cont. 1)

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
