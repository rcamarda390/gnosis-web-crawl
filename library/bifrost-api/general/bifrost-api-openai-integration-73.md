---
title: "OpenAI Integration: POST /openai/v1/decisions: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/v1/decisions: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-72.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-74.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/v1/decisions: responses (cont. 1).

## POST /openai/v1/decisions: responses (cont. 1)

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
- usage: object
  - input_tokens: integer
  - input_tokens_details: object. Present when the provider reports it
    - cached_tokens: integer
    - cache_write_tokens: integer
  - output_tokens: integer
  - output_tokens_details: object. Present when the provider reports it

## POST /openai/v1/decisions: responses (cont. 2)

    - reasoning_tokens: integer
  - total_tokens: integer
  - state_tokens: integer. Laya only
  - state_tokens_dropped: integer. Laya only
  - truncated: boolean. Laya only
  - truncated_questions: array of string. Laya only
- routing: object. Laya only. The checkpoint that answered and why, passed through untouched
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - request_type: string. Type of request that was made
  - pricing_request_type: string. Request type used for pricing, when it differs from request_type
  - routing_info: RoutingInfo. Which provider, model and key handled the attempt that produced this response or error, and what the caller asked for. Also sent as x-bifrost-routing-info-* response headers.
    - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
    - model: string. Model sent to that provider
    - key: string. Name of the stored key used, never its ID or secret
    - resolved_key_alias: ResolvedKeyAlias. Set only when the requested model matched a model alias on the key
      - model_id: string, required. Model ID sent to the provider
      - model_name: string. Canonical model name, used for pricing and logs
      - model_family: string. Resolved model family
    - is_fallback: boolean. True when a fallback served the request or returned the error. Omitted when false.
