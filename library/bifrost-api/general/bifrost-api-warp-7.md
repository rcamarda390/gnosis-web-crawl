---
title: "Warp: PUT /api/warp/config: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Warp: PUT /api/warp/config: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-warp.md
  - by-subject/bifrost-api/general/bifrost-api-warp-6.md
  - by-subject/bifrost-api/general/bifrost-api-warp-8.md
---

# Warp

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Warp: PUT /api/warp/config: responses (cont. 2).

## PUT /api/warp/config: responses (cont. 2)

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

## PUT /api/warp/config: responses (cont. 3)

- topic_discovery_min_requests: integer, required. How many requests that matched no topic have to be waiting before an hourly pass clusters them into new topics.. Default: 100
- vector_store_connected: boolean, required. Whether the shared runtime vector store is connected.

Response 400: Bad request. Schema: BifrostError

Response 403: Caller is not the local admin (OSS) and lacks Warp Update (enterprise)

Response 409: Embedding configuration cannot change during an active backfill

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## GET /api/warp/conversations

List the caller's Warp conversations

Returns the caller's own threads, most recent first, without their
messages. On a deployment without authentication every conversation
shares one owner, so the history is common to the deployment.

Registered only when Warp history storage is available.

Enterprise RBAC: requires WarpSession View.

Operation ID: listWarpConversations. Auth: ManagementBearerAuth.

### GET /api/warp/conversations: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| limit | query | no | integer | Maximum threads to return. Values above 100 are clamped to 100. Default: 50 |

### GET /api/warp/conversations: responses

Response 200: The caller's conversations

Content type: application/json. Schema: WarpConversationList

- conversations: array of WarpConversation, required
  - id: string, required
  - title: string, required. The opening question, trimmed.
  - message_count: integer, required
  - total_tokens: integer, required. Tokens spent on the thread's answers so far.
  - total_cost: number, required. Cost of the thread's answers so far.
  - created_at: string (date-time), required
  - updated_at: string (date-time), required

Response 400: Bad request. Schema: BifrostError

Response 403: Caller lacks WarpSession View (enterprise)

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError
