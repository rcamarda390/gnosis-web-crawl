---
title: "Routing: GET /api/routing/model-routers/{router_id}/status: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: GET /api/routing/model-routers/{router_id}/status: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-72.md
  - by-subject/bifrost-api/general/bifrost-api-routing-74.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: GET /api/routing/model-routers/{router_id}/status: responses (cont. 3).

## GET /api/routing/model-routers/{router_id}/status: responses (cont. 3)

- llm_default_prompt: string. The shipped classification guidance, served so a configuration client can seed its prompt editor and offer a reset without holding a copy that drifts from the gateway's. Present on status reads whether or not an llm block is configured; left out with llm, and in the warmup retry response.
- decision_defaults: object. The shipped decision-model per-tier criteria, served so a configuration client can seed its editors and offer resets. Filled on status reads; in the warmup retry response criteria is null. The fixed question, decision rule, and context rule are not exposed.
  - criteria: object or null, map of string to object
    - definition: string
    - signals: array of string
    - examples: array of string

Response 404: The model router is not saved. Schema: BifrostError

Response 503: The model router is saved but not loaded (the message says why), or the routing plugin could not report its status. Schema: BifrostError

## POST /api/routing/model-routers/{router_id}/status/retry

Retry a model router's failed warmup

Restarts one router's semantic classifier warmup when its state is failed. The retry runs asynchronously.

Operation ID: retryModelRouterWarmup. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/routing/model-routers/{router_id}/status/retry: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| router_id | path | yes | string | Model router id. |

## POST /api/routing/model-routers/{router_id}/status/retry: responses

Response 202: Warmup retry started

Content type: application/json. Schema: object
Runtime status of the semantic complexity classifier and, when configured, the LLM classifier. Never contains phrases, embeddings, or provider secrets.

## POST /api/routing/model-routers/{router_id}/status/retry: responses (cont. 1)

- state: string. disabled = no embedding configuration; warming = reference phrases are being embedded; ready = serving the current configuration; failed = the desired configuration failed to warm. One of: disabled, warming, ready, failed
- loaded: integer. Reference phrases embedded so far in the current warmup
- total: integer. Total reference phrases to embed in the current warmup
- serving_previous: boolean. When true with state=failed, the previous generation is still serving while the new one failed to warm
- failure_reason: string. Category of a warmup failure when state=failed. Provider and backend error bodies stay in server logs; this bounded vocabulary is what status clients receive.. One of: authentication, model_unavailable, rate_limited, timeout, provider_unavailable, vector_store_unavailable, invalid_response, unknown
- error: string. Warmup failure detail when state=failed
- cached_phrases: integer. How many phrase vectors the gateway currently holds in process for the configured provider and model. The cache is in-process only, since vectors cannot be read back out of a vector store, so a restart empties it while the saved phrases look unchanged. Zero means the next save re-embeds every phrase regardless of what changed.
- storage_mode: string. Where exemplar vectors are actually kept, which is not always what was configured. semantic.vector_store=vector_store degrades to embedded whenever no top-level vector store is configured, so this reports what is in force rather than what was asked for. Absent until a store has been resolved.. One of: embedded, vector_store
- namespace: string. The fingerprinted namespace the serving generation queries, for example BifrostComplexityRouter_<hash>. The backend holds no phrase text, so this is the only handle on the records the classifier owns in a shared vector store. Absent while nothing is serving.
