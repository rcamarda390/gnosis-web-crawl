---
title: "Routing: POST /api/routing/complexity-analyzer-status/retry: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/routing/complexity-analyzer-status/retry: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-28.md
  - by-subject/bifrost-api/general/bifrost-api-routing-30.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/routing/complexity-analyzer-status/retry: responses (cont. 1).

## POST /api/routing/complexity-analyzer-status/retry: responses (cont. 1)

- state: string. disabled = no embedding configuration; warming = reference phrases are being embedded; ready = serving the current configuration; failed = the desired configuration failed to warm. One of: disabled, warming, ready, failed
- loaded: integer. Reference phrases embedded so far in the current warmup
- total: integer. Total reference phrases to embed in the current warmup
- serving_previous: boolean. When true with state=failed, the previous generation is still serving while the new one failed to warm
- failure_reason: string. Category of a warmup failure when state=failed. Provider and backend error bodies stay in server logs; this bounded vocabulary is what status clients receive.. One of: authentication, model_unavailable, rate_limited, timeout, provider_unavailable, vector_store_unavailable, invalid_response, unknown
- error: string. Warmup failure detail when state=failed
- cached_phrases: integer. How many phrase vectors the gateway currently holds in process for the configured provider and model. The cache is in-process only, since vectors cannot be read back out of a vector store, so a restart empties it while the saved phrases look unchanged. Zero means the next save re-embeds every phrase regardless of what changed.
- storage_mode: string. Where exemplar vectors are actually kept, which is not always what was configured. semantic.vector_store=vector_store degrades to embedded whenever no top-level vector store is configured, so this reports what is in force rather than what was asked for. Absent until a store has been resolved.. One of: embedded, vector_store
- namespace: string. The fingerprinted namespace the serving generation queries, for example BifrostComplexityRouter_<hash>. The backend holds no phrase text, so this is the only handle on the records the classifier owns in a shared vector store. Absent while nothing is serving.

## POST /api/routing/complexity-analyzer-status/retry: responses (cont. 2)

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
