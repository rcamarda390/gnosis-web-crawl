---
title: "Decisions: POST /v1/decisions: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#decisions
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Decisions: POST /v1/decisions: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-decisions.md
  - by-subject/bifrost-api/general/bifrost-api-decisions-2.md
  - by-subject/bifrost-api/general/bifrost-api-decisions-4.md
---

# Decisions

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#decisions · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Decisions: POST /v1/decisions: responses (cont. 1).

## POST /v1/decisions: responses (cont. 1)

- variant 1: DecisionResponse
  - id: string. Unique identifier for the decision response
  - model: string, required. Model that performed the decision
  - answers: array of DecisionAnswer, required. One answer per question, in question order
    - type: string, required. The question's type, or refusal when the model declined to answer
    - name: string or null. The question's name, when it had one. OpenAI sends null for an unnamed question
    - probability: number. Predicate answers. Probability in [0,1] that the condition is true
    - choice: one of: string, boolean. Choice answers. The chosen value
    - score: number. Score answers. Probability-weighted level index
    - box: object. Box answers. Each edge is a fraction from 0 to 1 of the image's height (top, bottom) or width (left, right), measured from its top-left
      - top: number, required
      - bottom: number, required
      - left: number, required
      - right: number, required
    - probabilities: array of object. Distribution over choices or levels, in question order, when supplied
      - value: one of: string, boolean, number. The choice value, or the level index
      - label: string. Score answers. The level's label
      - probability: number
    - confidence: number. Model confidence for this answer, when supplied
    - legend: object, map of string to any. Score answers. Level index to description, when supplied
    - answer_confidence: number. Laya only. Calibrated probability of the reported answer
    - action: object. Laya only. Action head output, passed through untouched
    - abstention: string. Laya only, when min_confidence is set. One of: passed, abstained, unevaluated
    - abstention_threshold: number. Laya only, when min_confidence is set
    - low_confidence: boolean. Laya only, when min_confidence is set
  - usage: BifrostLLMUsage. Token usage information

## POST /v1/decisions: responses (cont. 2)

    - prompt_tokens: integer. Total input tokens including any prompt-cache tokens (read + write). Subtract prompt_tokens_details.cached_read_tokens and prompt_tokens_details.cached_write_tokens to get the non-cached portion.
    - prompt_tokens_details: ChatPromptTokensDetails
      - text_tokens: integer
      - audio_tokens: integer
      - image_tokens: integer
      - cached_read_tokens: integer. Tokens served from the prompt cache (cache hit). These tokens are already included in prompt_tokens and are billed at the reduced cache-read rate. Populated for all providers that support prompt caching (Anthropic, Bedrock, OpenAI, Gemini, xAI, etc.).
      - cached_write_tokens: integer. Tokens written to the prompt cache on this request (cache creation / write). These tokens are already included in prompt_tokens and are billed at the cache-creation rate. Populated for providers that separately report cache write tokens (Anthropic, Bedrock).
    - completion_tokens: integer. Number of output/completion tokens generated.
    - completion_tokens_details: ChatCompletionTokensDetails
      - text_tokens: integer
      - accepted_prediction_tokens: integer
      - audio_tokens: integer
      - citation_tokens: integer
      - num_search_queries: integer. Deprecated, use tool_usage.web_search.num_requests. Will be removed in 3.0.0.. Deprecated
      - reasoning_tokens: integer
      - image_tokens: integer
      - rejected_prediction_tokens: integer
    - total_tokens: integer
    - tool_usage: object. Counts of provider-hosted (server-side) tool calls billed per call.
      - web_search: object
    - cost: BifrostCost. Cost breakdown for the request
      - input_tokens_cost: number
      - output_tokens_cost: number
      - reasoning_tokens_cost: number. Cost for reasoning/thinking tokens (reasoning models)
      - citation_tokens_cost: number. Cost for citation tokens
      - search_queries_cost: number. Cost for web search queries
      - request_cost: number
