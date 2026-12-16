---
title: "Warp: PUT /api/warp/config: request body (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Warp: PUT /api/warp/config: request body (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-warp.md
  - by-subject/bifrost-api/general/bifrost-api-warp-4.md
  - by-subject/bifrost-api/general/bifrost-api-warp-6.md
---

# Warp

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Warp: PUT /api/warp/config: request body (cont. 1).

## PUT /api/warp/config: request body (cont. 1)

- enabled: boolean. Default: false
- provider: string. Required when enabled is true, and must name a provider registered in this Bifrost deployment - the built-in providers plus any custom ones it has registered. There is deliberately no fixed enum: the registry is per-deployment, so an enum would reject valid custom provider names. An unregistered name is rejected with 400.
- model: string. Required when enabled is true.
- api_key_id: string. Which of the provider's configured keys Warp should use. Empty is valid and common: a provider on a trusted network, or one using ambient IAM credentials, needs no key at all.
- virtual_key_id: string. ID of a virtual key Warp's model calls present when the person asking has no user identity of their own: the local admin, or a deployment without an identity provider. Needed for that caller while enforce_auth_on_inference is on; signed-in users are governed as themselves and never use it. Omitted keeps the stored value, and "" clears it. A key that does not exist, or is inactive, is rejected with 400 when the value changes.
- additional_models: array of WarpModel. The models to expose beside the default (provider and model above). Replaced whole on every write, like the default itself: leaving the field out clears the list. Every entry must be complete whether or not enabled is true, must name a registered provider, and must not repeat the provider and model of the default or of another entry. Any of those is rejected with 400.
  - provider: string, required. A provider registered in this Bifrost deployment.
  - model: string, required
  - api_key_id: string. Which of the provider's configured keys this model uses. A reference, not a credential. Omitted when the provider's whole key pool is used.
- max_iterations: integer. Zero means "use the default".
- request_timeout_seconds: integer. Zero means "use the default".

## PUT /api/warp/config: request body (cont. 2)

- history_retention_days: integer. How long a saved chat is kept after its last turn. Zero means "use the default"; there is no maximum, because the per-owner conversation cap already bounds the table and how long a transcript stays readable is a policy question with no technically correct ceiling.
- system_prompt_suffix: string
- temperature: number or null. Sampling temperature for Warp's model. Omitted or null leaves it unset, so the provider applies its own default; 0 is a real, fully deterministic value.
- reasoning_effort: string. Reasoning effort for a reasoning model. Omitted or empty sends none.. One of: , none, minimal, low, medium, high, xhigh, max
- embedding_provider: string. Required when enabled is true.
- embedding_model: string. Required when enabled is true.
- embedding_api_key_id: string
- embedding_dimension: integer. Must be positive when enabled is true.
- log_vector_store_namespace: string. Default: "BifrostWarpLogs"
- semantic_search_threshold: number. Minimum similarity for semantic log search, in 0..1 as (1 + cosine) / 2: 0.5 is cosine 0 and 1 is cosine 1. The mapping holds for cosine-scored indexes only. A Pinecone score is read as cosine without checking the index metric, so a Pinecone index must use the cosine metric. Zero means "use the default". ValidateConfigInput resolves an explicit zero before validating, so the write is accepted; the resolved value on WarpConfig keeps the positive bound.. Default: 0.5
- semantic_search_limit: integer. Zero means "use the default", resolved before validation.. Default: 10
- topic_discovery_min_requests: one of: integer, any. How many requests that matched no topic have to be waiting before an hourly pass clusters them into new topics, from 10 to 20000. Omitted keeps the stored value; zero means "use the default", resolved before validation. 1 to 9 are refused.
