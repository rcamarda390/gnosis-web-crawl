---
title: "Routing: POST /api/routing/model-routers/{router_id}/phrases: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/routing/model-routers/{router_id}/phrases: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-57.md
  - by-subject/bifrost-api/general/bifrost-api-routing-59.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/routing/model-routers/{router_id}/phrases: responses (cont. 1).

## POST /api/routing/model-routers/{router_id}/phrases: responses (cont. 1)

  - keywords: object, required. Reference phrases for semantic complexity classification, one list per tier. Each request is embedded and takes the tier of its nearest phrase. Entries should be whole example prompts rather than individual keywords. Each phrase is limited to 2000 characters, the normalized lists may contain at most 750 phrases combined, and the same phrase cannot appear in two tiers. The field names predate semantic classification and are kept for backward compatibility.
    - simple_keywords: array of string, required. Reference phrases for the SIMPLE tier (50 built-in defaults)
    - medium_keywords: array of string, required. Reference phrases for the MEDIUM tier (50 built-in defaults)
    - complex_keywords: array of string, required. Reference phrases for the COMPLEX tier (50 built-in defaults)
  - classifier: string. Primary complexity classifier. llm classifies with the model in the llm block.. One of: semantic, decision, llm. Default: "semantic"
  - semantic: object. Embedding configuration for semantic complexity classification. When absent, no complexity tier is published and rules referencing complexity_tier fall through. The provider must have an enabled key.
    - provider: string, required. Provider used for embedding calls (must have an enabled key)
    - embedding_model: string, required. Embedding model, e.g. text-embedding-3-small
    - timeout: one of: string, number. Ceiling on the inline embedding call. Accepts a duration string ("1.5s") or milliseconds as a number. Default 1.5s; exceeding it publishes no tier for that request.
    - min_similarity: number. Similarity floor for the nearest reference phrase; below it no tier is published. 0 (default) accepts the nearest eligible match. Compared against the vector store backend's own similarity scale (raw cosine for chromem/Qdrant/Pinecone/Redis, certainty for Weaviate).

## POST /api/routing/model-routers/{router_id}/phrases: responses (cont. 2)

    - message_history_count: integer. Number of recent user messages joined oldest-first into the embedded text. 1 (default) embeds only the latest message. System prompts and assistant replies are never embedded.
    - count_toward_budgets: boolean. Whether embedding usage counts toward virtual-key budgets (default false)
    - vector_store: string. Where reference-phrase embeddings live. embedded (default) uses the built-in in-memory store, so phrases are re-embedded on every restart. vector_store uses the top-level vector_store when one is configured and falls back to the embedded store otherwise.. One of: embedded, vector_store
    - fallback: string. What answers when semantic classification produces no tier. none (the default) records the request as skipped, llm uses the configured chat model, and decision uses the configured decision model.. One of: none, llm, decision
  - decision: object. Decision-model complexity-classifier request settings. Credentials come from the selected provider's configuration.
    - provider: string. Provider serving the decision model, e.g. typesafe, cloudflare (Clef), or a custom provider with base_provider_type typesafe (Laya, Nimble). Set together with model; leave both empty for typesafe/jev-latest.
    - model: string. Decision model on that provider, e.g. jev-latest, @cf/cloudflare/clef-flash, nimble-latest, english. Set together with provider; leave both empty for typesafe/jev-latest.
    - previous_message_count: integer. Number of preceding user messages sent with the current user request. Assistant messages are excluded.. Default: 1
    - timeout: one of: string, number. Maximum decision-model classification latency. Accepts a duration string or milliseconds as a number; default 1500ms.
