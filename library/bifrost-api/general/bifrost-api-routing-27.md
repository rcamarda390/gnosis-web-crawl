---
title: "Routing: DELETE /api/routing/complexity-analyzer-generations/{namespace}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: DELETE /api/routing/complexity-analyzer-generations/{namespace}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-26.md
  - by-subject/bifrost-api/general/bifrost-api-routing-28.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: DELETE /api/routing/complexity-analyzer-generations/{namespace}.

## DELETE /api/routing/complexity-analyzer-generations/{namespace}

Delete a retired complexity generation

Removes one retired exemplar generation and the vectors it holds. The serving generation is refused, as are namespaces outside the classifier's own naming scheme, so this cannot drop an unrelated collection sharing the same backend. Deleting a generation that is already gone succeeds.

Operation ID: deleteComplexityGeneration. Auth: ManagementBearerAuth.

### DELETE /api/routing/complexity-analyzer-generations/{namespace}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| namespace | path | yes | string | The fingerprinted namespace to remove, as returned by the generations listing. |

### DELETE /api/routing/complexity-analyzer-generations/{namespace}: responses

Response 200: Generation deleted

Content type: application/json. Schema: object

- status: string
- namespace: string

Response 400: The namespace is not a complexity routing generation. Schema: BifrostError

Response 409: The generation is currently serving classification requests. Schema: BifrostError

Response 503: The vector store could not be reached. Schema: BifrostError

## GET /api/routing/complexity-analyzer-status

Get complexity classifier status

Returns the runtime status of the semantic complexity classifier (disabled, warming, ready, or failed), including warmup progress and whether a previous generation is still serving. When the llm fallback block is configured, also returns its readiness and the shipped default classification prompt.

Operation ID: getComplexityAnalyzerStatus. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/routing/complexity-analyzer-status: responses

Response 200: Complexity classifier status retrieved successfully

Content type: application/json. Schema: object
Runtime status of the semantic complexity classifier and, when configured, the LLM classifier. Never contains phrases, embeddings, or provider secrets.

## GET /api/routing/complexity-analyzer-status: responses (cont. 1)

- state: string. disabled = no embedding configuration; warming = reference phrases are being embedded; ready = serving the current configuration; failed = the desired configuration failed to warm. One of: disabled, warming, ready, failed
- loaded: integer. Reference phrases embedded so far in the current warmup
- total: integer. Total reference phrases to embed in the current warmup
- serving_previous: boolean. When true with state=failed, the previous generation is still serving while the new one failed to warm
- failure_reason: string. Category of a warmup failure when state=failed. Provider and backend error bodies stay in server logs; this bounded vocabulary is what status clients receive.. One of: authentication, model_unavailable, rate_limited, timeout, provider_unavailable, vector_store_unavailable, invalid_response, unknown
- error: string. Warmup failure detail when state=failed
- cached_phrases: integer. How many phrase vectors the gateway currently holds in process for the configured provider and model. The cache is in-process only, since vectors cannot be read back out of a vector store, so a restart empties it while the saved phrases look unchanged. Zero means the next save re-embeds every phrase regardless of what changed.
- storage_mode: string. Where exemplar vectors are actually kept, which is not always what was configured. semantic.vector_store=vector_store degrades to embedded whenever no top-level vector store is configured, so this reports what is in force rather than what was asked for. Absent until a store has been resolved.. One of: embedded, vector_store
- namespace: string. The fingerprinted namespace the serving generation queries, for example BifrostComplexityRouter_<hash>. The backend holds no phrase text, so this is the only handle on the records the classifier owns in a shared vector store. Absent while nothing is serving.
