---
title: "Routing: GET /api/routing/complexity-analyzer-status: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: GET /api/routing/complexity-analyzer-status: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-27.md
  - by-subject/bifrost-api/general/bifrost-api-routing-29.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: GET /api/routing/complexity-analyzer-status: responses (cont. 2).

## GET /api/routing/complexity-analyzer-status: responses (cont. 2)

- capture_available: boolean. Whether there is a vector store to keep captured request vectors in, for phrase suggestions. When false, capture_unavailable_reason says why.
- capture_unavailable_reason: string. Why requests are not captured: no_vector_store = no top-level vector store is configured; embedded_vector_store = the configured store is the embedded one (Chromem), which capture does not use. Absent when capture_available is true.. One of: no_vector_store, embedded_vector_store
- llm: object. Present on status reads, where state is disabled when no llm block is configured; left out when the llm status could not be read, and in the warmup retry response.
  - state: string. disabled = no llm configuration; ready = the llm block is configured. The classifier has no warmup, so it is ready as soon as it is saved.. One of: disabled, ready
- suggestion_default_instructions: string. The shipped phrase-suggestion instructions, served so a configuration client can seed its editor and offer a reset. The tier definitions and fixed output and safety rules are not exposed.
- suggestion_default_tier_instructions: string. The shipped tier-step instructions for suggestions, served so a configuration client can seed its editor and offer a reset. The tier definitions, examples and fixed output and safety rules are not exposed.
- suggestion_default_tier_prompt: string. Model router status only: the llm tier prompt this router's suggestion runs send while it is not edited, rendered from the router (its tier definitions and its own phrases as examples).
- suggestion_default_tier_criteria: object, map of string to object. Model router status only: the per-tier criteria a decision tier step sends while they are not edited, rendered from the router.
  - definition: string
  - signals: array of string
  - examples: array of string

## GET /api/routing/complexity-analyzer-status: responses (cont. 3)

- llm_default_prompt: string. The shipped classification guidance, served so a configuration client can seed its prompt editor and offer a reset without holding a copy that drifts from the gateway's. Present on status reads whether or not an llm block is configured; left out with llm, and in the warmup retry response.
- decision_defaults: object. The shipped decision-model per-tier criteria, served so a configuration client can seed its editors and offer resets. Filled on status reads; in the warmup retry response criteria is null. The fixed question, decision rule, and context rule are not exposed.
  - criteria: object or null, map of string to object
    - definition: string
    - signals: array of string
    - examples: array of string

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## POST /api/routing/complexity-analyzer-status/retry

Retry failed complexity classifier warmup

Restarts the saved semantic classifier warmup only when its current state is failed. The retry runs asynchronously and does not change the saved configuration.

Operation ID: retryComplexityAnalyzerWarmup. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/routing/complexity-analyzer-status/retry: responses

Response 202: Semantic warmup retry accepted

Content type: application/json. Schema: object
Runtime status of the semantic complexity classifier and, when configured, the LLM classifier. Never contains phrases, embeddings, or provider secrets.
