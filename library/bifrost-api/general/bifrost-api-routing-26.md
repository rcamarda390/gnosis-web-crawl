---
title: "Routing: POST /api/routing/complexity-analyzer-config/reset: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/routing/complexity-analyzer-config/reset: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-25.md
  - by-subject/bifrost-api/general/bifrost-api-routing-27.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/routing/complexity-analyzer-config/reset: responses (cont. 4).

## POST /api/routing/complexity-analyzer-config/reset: responses (cont. 4)

- llm: object. Chat-completion (LLM) classifier settings. Used as the primary classifier when classifier is llm, and as the fallback when semantic.fallback selects llm, where it runs only after semantic classification produces no tier. Otherwise the block is kept but not used. Tier names (SIMPLE, MEDIUM, COMPLEX) and the response format are fixed: the gateway always appends a non-editable reinforcement stating them.
  - provider: string, required. Provider used to run the classification chat completion (must have an enabled key)
  - model: string, required. Chat model asked to name the tier. Every classification it makes waits on one completion from this model, so pick a small, fast one.
  - timeout: one of: string, number. Per-request classification timeout. Accepts a duration string ("2s") or milliseconds as a number. Default 4s. On timeout no complexity tier is published and the request is recorded as skipped.
  - prompt: string. Replaces the shipped classification guidance (max 4000 characters); empty means the shipped guidance is used. The tier-name and response-format reinforcement is appended by the gateway either way and cannot be edited.
  - message_history_count: integer. How many of the most recent user messages are given to the classifier, oldest first (default 1, the latest message only). Only user turns count; system prompts and assistant replies are never sent.
  - count_toward_budgets: boolean. Whether classification completion cost counts toward virtual-key budgets (record-only, never enforced; default false)
- session: object. Session-aware complexity routing. When enabled and a supported session identity is present, Bifrost retains the highest tier observed across normally sequential turns for 24 hours of inactivity. It uses the configured primary classifier and is independent of provider session stickiness.
  - enabled: boolean, required. Enable monotonic session tier retention; default is false.

## POST /api/routing/complexity-analyzer-config/reset: responses (cont. 5)

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## GET /api/routing/complexity-analyzer-generations

List complexity classifier generations

Lists the exemplar generations held in the vector store for semantic complexity routing, flagging the one currently serving. Every configuration change mints a new fingerprinted generation; a node-local store reclaims the previous one automatically, but on a shared external store retired generations are kept because another replica may still be serving them. The store holds no phrase text, so this listing is the only way to identify what has accumulated.

Operation ID: listComplexityGenerations. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/routing/complexity-analyzer-generations: responses

Response 200: Generations retrieved successfully

Content type: application/json. Schema: object
The exemplar generations the vector store currently holds for semantic complexity routing.

- generations: array of object. One entry per fingerprinted namespace, ordered by name. Empty when no vector store has been resolved.
  - namespace: string. The fingerprinted namespace holding the generation.
  - active: boolean. Whether classification currently queries this generation. Exactly one is active while the classifier is ready; every other entry is retired and unreachable by any request.

Response 503: The vector store could not be enumerated. Schema: BifrostError
