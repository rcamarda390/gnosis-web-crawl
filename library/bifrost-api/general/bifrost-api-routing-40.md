---
title: "Routing: GET /api/routing/model-routers/defaults: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: GET /api/routing/model-routers/defaults: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-39.md
  - by-subject/bifrost-api/general/bifrost-api-routing-41.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: GET /api/routing/model-routers/defaults: responses (cont. 2).

## GET /api/routing/model-routers/defaults: responses (cont. 2)

    - provider: string, required. Provider used for embedding calls (must have an enabled key)
    - embedding_model: string, required. Embedding model, e.g. text-embedding-3-small
    - timeout: one of: string, number. Ceiling on the inline embedding call. Accepts a duration string ("1.5s") or milliseconds as a number. Default 1.5s; exceeding it publishes no tier for that request.
    - min_similarity: number. Similarity floor for the nearest reference phrase; below it no tier is published. 0 (default) accepts the nearest eligible match. Compared against the vector store backend's own similarity scale (raw cosine for chromem/Qdrant/Pinecone/Redis, certainty for Weaviate).
    - message_history_count: integer. Number of recent user messages joined oldest-first into the embedded text. 1 (default) embeds only the latest message. System prompts and assistant replies are never embedded.
    - count_toward_budgets: boolean. Whether embedding usage counts toward virtual-key budgets (default false)
    - vector_store: string. Where reference-phrase embeddings live. embedded (default) uses the built-in in-memory store, so phrases are re-embedded on every restart. vector_store uses the top-level vector_store when one is configured and falls back to the embedded store otherwise.. One of: embedded, vector_store
    - fallback: string. What answers when semantic classification produces no tier. none (the default) records the request as skipped, llm uses the configured chat model, and decision uses the configured decision model.. One of: none, llm, decision
  - decision: object. Decision-model complexity-classifier request settings. Credentials come from the selected provider's configuration.
    - provider: string. Provider serving the decision model, e.g. typesafe, cloudflare (Clef), or a custom provider with base_provider_type typesafe (Laya, Nimble). Set together with model; leave both empty for typesafe/jev-latest.

## GET /api/routing/model-routers/defaults: responses (cont. 3)

    - model: string. Decision model on that provider, e.g. jev-latest, @cf/cloudflare/clef-flash, nimble-latest, english. Set together with provider; leave both empty for typesafe/jev-latest.
    - previous_message_count: integer. Number of preceding user messages sent with the current user request. Assistant messages are excluded.. Default: 1
    - timeout: one of: string, number. Maximum decision-model classification latency. Accepts a duration string or milliseconds as a number; default 1500ms.
    - min_confidence: number. Confidence an answer must reach to publish its tier. An answer below it publishes no tier. A missing confidence is derived from the tier probabilities; an answer with neither is kept. 0 keeps every answer.. Default: 0
    - criteria: object. Per-tier overrides of the shipped decision-model definitions, signals, and examples. Any tier or field left out sends the default.
      - SIMPLE: object
      - MEDIUM: object
      - COMPLEX: object
  - llm: object. Chat-completion (LLM) classifier settings. Used as the primary classifier when classifier is llm, and as the fallback when semantic.fallback selects llm, where it runs only after semantic classification produces no tier. Otherwise the block is kept but not used. Tier names (SIMPLE, MEDIUM, COMPLEX) and the response format are fixed: the gateway always appends a non-editable reinforcement stating them.
    - provider: string, required. Provider used to run the classification chat completion (must have an enabled key)
    - model: string, required. Chat model asked to name the tier. Every classification it makes waits on one completion from this model, so pick a small, fast one.
    - timeout: one of: string, number. Per-request classification timeout. Accepts a duration string ("2s") or milliseconds as a number. Default 4s. On timeout no complexity tier is published and the request is recorded as skipped.
