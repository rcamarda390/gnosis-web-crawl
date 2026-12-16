---
title: "Routing: PUT /api/governance/complexity-analyzer-config: request body (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: PUT /api/governance/complexity-analyzer-config: request body (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-4.md
  - by-subject/bifrost-api/general/bifrost-api-routing-6.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: PUT /api/governance/complexity-analyzer-config: request body (cont. 3).

## PUT /api/governance/complexity-analyzer-config: request body (cont. 3)

  - model: string. Decision model on that provider, e.g. jev-latest, @cf/cloudflare/clef-flash, nimble-latest, english. Set together with provider; leave both empty for typesafe/jev-latest.
  - previous_message_count: integer. Number of preceding user messages sent with the current user request. Assistant messages are excluded.. Default: 1
  - timeout: one of: string, number. Maximum decision-model classification latency. Accepts a duration string or milliseconds as a number; default 1500ms.
  - min_confidence: number. Confidence an answer must reach to publish its tier. An answer below it publishes no tier. A missing confidence is derived from the tier probabilities; an answer with neither is kept. 0 keeps every answer.. Default: 0
  - criteria: object. Per-tier overrides of the shipped decision-model definitions, signals, and examples. Any tier or field left out sends the default.
    - SIMPLE: object
      - definition: string. Replaces this tier's shipped definition. Omit to use the default.
      - signals: array of string. Replaces this tier's shipped signals. Omit to use the default.
      - examples: array of string. Replaces this tier's shipped examples. Omit to use the default.
    - MEDIUM: object
      - definition: string. Replaces this tier's shipped definition. Omit to use the default.
      - signals: array of string. Replaces this tier's shipped signals. Omit to use the default.
      - examples: array of string. Replaces this tier's shipped examples. Omit to use the default.
    - COMPLEX: object
      - definition: string. Replaces this tier's shipped definition. Omit to use the default.
      - signals: array of string. Replaces this tier's shipped signals. Omit to use the default.
      - examples: array of string. Replaces this tier's shipped examples. Omit to use the default.

## PUT /api/governance/complexity-analyzer-config: request body (cont. 4)

- llm: object. Chat-completion (LLM) classifier settings. Used as the primary classifier when classifier is llm, and as the fallback when semantic.fallback selects llm, where it runs only after semantic classification produces no tier. Otherwise the block is kept but not used. Tier names (SIMPLE, MEDIUM, COMPLEX) and the response format are fixed: the gateway always appends a non-editable reinforcement stating them.
  - provider: string, required. Provider used to run the classification chat completion (must have an enabled key)
  - model: string, required. Chat model asked to name the tier. Every classification it makes waits on one completion from this model, so pick a small, fast one.
  - timeout: one of: string, number. Per-request classification timeout. Accepts a duration string ("2s") or milliseconds as a number. Default 4s. On timeout no complexity tier is published and the request is recorded as skipped.
  - prompt: string. Replaces the shipped classification guidance (max 4000 characters); empty means the shipped guidance is used. The tier-name and response-format reinforcement is appended by the gateway either way and cannot be edited.
  - message_history_count: integer. How many of the most recent user messages are given to the classifier, oldest first (default 1, the latest message only). Only user turns count; system prompts and assistant replies are never sent.
  - count_toward_budgets: boolean. Whether classification completion cost counts toward virtual-key budgets (record-only, never enforced; default false)
- session: object. Session-aware complexity routing. When enabled and a supported session identity is present, Bifrost retains the highest tier observed across normally sequential turns for 24 hours of inactivity. It uses the configured primary classifier and is independent of provider session stickiness.
  - enabled: boolean, required. Enable monotonic session tier retention; default is false.

## PUT /api/governance/complexity-analyzer-config: responses

Response 200: Complexity analyzer config updated successfully

Content type: application/json. Schema: any and any and any
Full runtime configuration for complexity routing analysis.
