---
title: "Routing: POST /api/routing/model-routers/{router_id}/phrases: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/routing/model-routers/{router_id}/phrases: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-58.md
  - by-subject/bifrost-api/general/bifrost-api-routing-60.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/routing/model-routers/{router_id}/phrases: responses (cont. 3).

## POST /api/routing/model-routers/{router_id}/phrases: responses (cont. 3)

    - min_confidence: number. Confidence an answer must reach to publish its tier. An answer below it publishes no tier. A missing confidence is derived from the tier probabilities; an answer with neither is kept. 0 keeps every answer.. Default: 0
    - criteria: object. Per-tier overrides of the shipped decision-model definitions, signals, and examples. Any tier or field left out sends the default.
      - SIMPLE: object
      - MEDIUM: object
      - COMPLEX: object
  - llm: object. Chat-completion (LLM) classifier settings. Used as the primary classifier when classifier is llm, and as the fallback when semantic.fallback selects llm, where it runs only after semantic classification produces no tier. Otherwise the block is kept but not used. Tier names (SIMPLE, MEDIUM, COMPLEX) and the response format are fixed: the gateway always appends a non-editable reinforcement stating them.
    - provider: string, required. Provider used to run the classification chat completion (must have an enabled key)
    - model: string, required. Chat model asked to name the tier. Every classification it makes waits on one completion from this model, so pick a small, fast one.
    - timeout: one of: string, number. Per-request classification timeout. Accepts a duration string ("2s") or milliseconds as a number. Default 4s. On timeout no complexity tier is published and the request is recorded as skipped.
    - prompt: string. Replaces the shipped classification guidance (max 4000 characters); empty means the shipped guidance is used. The tier-name and response-format reinforcement is appended by the gateway either way and cannot be edited.
    - message_history_count: integer. How many of the most recent user messages are given to the classifier, oldest first (default 1, the latest message only). Only user turns count; system prompts and assistant replies are never sent.

## POST /api/routing/model-routers/{router_id}/phrases: responses (cont. 4)

    - count_toward_budgets: boolean. Whether classification completion cost counts toward virtual-key budgets (record-only, never enforced; default false)
  - session: object. Session-aware complexity routing. When enabled and a supported session identity is present, Bifrost retains the highest tier observed across normally sequential turns for 24 hours of inactivity. It uses the configured primary classifier and is independent of provider session stickiness.
    - enabled: boolean, required. Enable monotonic session tier retention; default is false.
  - suggestions: object. Phrase suggestions for the semantic router. When enabled, a sample of the vectors the semantic classifier already computes is kept under each request's log ID (request text stays in the logs), and a run on the schedule clusters that traffic and asks the suggestion model for phrases. Vectors are captured only into the top-level vector_store, and not when that is Chromem, which keeps them in each gateway's memory; with no vector_store, or only the semantic classifier's embedded store, nothing is captured and no run has traffic to read. Captured vectors are deleted with their logs, and become due for deletion after lookback_days or the log retention, whichever is shorter; an hourly cleanup removes them, so one can remain up to an hour past that, and longer while the vector store is unavailable.
