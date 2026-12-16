---
title: "Warp: GET /api/warp/config: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Warp: GET /api/warp/config: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-warp.md
  - by-subject/bifrost-api/general/bifrost-api-warp-3.md
  - by-subject/bifrost-api/general/bifrost-api-warp-5.md
---

# Warp

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Warp: GET /api/warp/config: responses (cont. 2).

## GET /api/warp/config: responses (cont. 2)

- history_retention_days: integer, required. How long a saved chat is kept after its last turn. Resolved value, so a row that never set one reports the default rather than zero. Deliberately separate from logs_store.retention_days: how long request telemetry is worth storing and how long someone's conversations stay theirs to reopen are different questions, and one number cannot answer both without either discarding transcripts early or keeping logs late.. Default: 30
- system_prompt_suffix: string. Appended to Warp's built-in system prompt. Additive only: an operator can teach Warp local naming conventions, but cannot remove the tool-use and scoping instructions the built-in prompt establishes.
- temperature: number or null. Sampling temperature for Warp's model. Omitted or null leaves it unset, so the provider applies its own default; 0 is a real, fully deterministic value.
- reasoning_effort: string. Reasoning effort for a reasoning model. Omitted or empty sends none.. One of: , none, minimal, low, medium, high, xhigh, max
- embedding_provider: string, required. Provider used to embed gateway conversations for semantic search.
- embedding_model: string, required. Embedding model used for both indexing and queries.
- embedding_api_key_id: string. Optional reference to one of the embedding provider's configured keys.
- embedding_dimension: integer, required
- log_vector_store_namespace: string, required. Default: "BifrostWarpLogs"
- semantic_search_threshold: number, required. Minimum similarity for semantic log search, in 0..1 as (1 + cosine) / 2: 0.5 is cosine 0 and 1 is cosine 1. The mapping holds for cosine-scored indexes only. A Pinecone score is read as cosine without checking the index metric, so a Pinecone index must use the cosine metric.. Default: 0.5
- semantic_search_limit: integer, required. Default: 10

## GET /api/warp/config: responses (cont. 3)

- topic_discovery_min_requests: integer, required. How many requests that matched no topic have to be waiting before an hourly pass clusters them into new topics.. Default: 100
- vector_store_connected: boolean, required. Whether the shared runtime vector store is connected.

Response 403: Caller lacks Warp View (enterprise)

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## PUT /api/warp/config

Update Warp configuration

Writes Warp's settings. Administrators only.

A single write points the server at a provider key and a model it will
then call on its own behalf, which is not something an ordinary dashboard
user should be able to do. In OSS only the local admin may write; in
enterprise the caller needs Warp Update. Anyone else gets 403. The
response carries the key reference back, not a redacted credential -
there is no secret stored here to redact.

api_key_id is a reference, not a credential, so it round-trips in the
clear and needs no omitted-versus-empty rule: omitting it writes an empty
value and clears the stored reference.

provider and model are Warp's default model. additional_models
lists the others a chat request may name, so this write is also what
decides which models dashboard users can switch between: they pick among
what is stored here and cannot add to it.

Operation ID: updateWarpConfig. Auth: ManagementBearerAuth.

## PUT /api/warp/config: request body

Required: yes.

Content type: application/json. Schema: WarpConfigInput
The write body. Only a config that claims to be usable has to be complete: when enabled is false, provider and model may be empty, so an operator can fill the form in over more than one sitting. Switching enabled on is what makes the rest required - see the conditional below, which mirrors what the server enforces so a generated client learns the rule from the schema rather than from a rejected request.
