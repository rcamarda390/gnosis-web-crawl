---
title: "OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/embeddings: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/embeddings: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-16.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-18.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/embeddings: responses (cont. 4).

## POST /openai/openai/deployments/{deployment-id}/embeddings: responses (cont. 4)

  - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
    - (fields of ModelProvider listed above)
  - original_model_requested: string. Deprecated: use routing_info.primary_model when routing_info.is_fallback is true, otherwise routing_info.model. For the model the caller asked for, read routing_info.requested_model.. Deprecated
  - resolved_model_used: string. Deprecated: use routing_info.resolved_key_alias.model_id when an alias matched, otherwise routing_info.model.. Deprecated
  - latency: integer (int64). Request latency in milliseconds. On a stream each chunk carries its own latency and the last chunk the total.
  - upstream_latency: integer (int64). Milliseconds spent waiting on the provider, summed over every attempt, retry and fallback. Absent when unknown.
  - chunk_index: integer. Index of the chunk for streaming responses, 0 otherwise
  - raw_request: any. Raw provider request, when raw request capture is enabled
  - raw_response: any. Raw provider response, when raw response capture is enabled
  - cache_debug: BifrostCacheDebug
    - cache_hit: boolean
    - cache_id: string
    - hit_type: string
    - requested_provider: string
    - requested_model: string
    - provider_used: string
    - model_used: string
    - input_tokens: integer
    - threshold: number
    - similarity: number
    - cache_hit_latency: integer (int64). Milliseconds spent serving a cache hit. Set only on a hit.
  - routing_metadata: object. Billable internal calls the routing plugin made while classifying the request's complexity
    - calls: array of object
      - request_type: string

## POST /openai/openai/deployments/{deployment-id}/embeddings: responses (cont. 5)

      - provider_used: string
      - model_used: string
      - input_tokens: integer
      - output_tokens: integer
      - count_toward_budgets: boolean
  - guardrail_debug: BifrostGuardrailMetadata. Guardrail judge calls and matches recorded for a request.
    - judge_calls: array of BifrostGuardrailJudgeCall. Billable guardrail judge invocations (LLM-backed guardrail providers)
      - phase: string
      - rule_id: integer
      - rule_name: string
      - guardrail_name: string
      - guardrail_provider: string
      - action: string
      - reason: string
      - judge_provider: string
      - judge_model: string
      - judge_request_type: string
      - prompt_tokens: integer
      - prompt_tokens_details: object
      - completion_tokens: integer
      - completion_tokens_details: object
      - total_tokens: integer
    - detections: array of BifrostGuardrailDetection. Guardrail matches. Enforced rules record detect-only matches; output-monitor rules record every match they see, with the action enforcement would have taken.
      - phase: string. Phase the match was found in (input, output, or mcp-<source>)
      - rule_id: integer
      - rule_name: string
      - guardrail_name: string. Guardrail profile that matched
      - guardrail_provider: string. Guardrail provider type of the profile (for example regex or bedrock)
      - reason: string
      - assessments: array of string. Sanitized policy categories; never the matched text
      - action: string. What the guardrail did, or would have done when the rule only monitors. One of: detect, block, redact, transform
      - enforced: boolean. False when an output-monitor rule recorded the match without acting on it
  - parse_errors: array of object. Errors hit while parsing JSONL batch results
    - code: string
    - message: string
    - param: string
    - line: integer
  - converted_request_type: string
