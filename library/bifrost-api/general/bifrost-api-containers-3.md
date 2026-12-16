---
title: "Containers: GET /v1/containers: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#containers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Containers: GET /v1/containers: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-containers.md
  - by-subject/bifrost-api/general/bifrost-api-containers-2.md
  - by-subject/bifrost-api/general/bifrost-api-containers-4.md
---

# Containers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#containers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Containers: GET /v1/containers: responses (cont. 4).

## GET /v1/containers: responses (cont. 4)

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

## GET /v1/containers: responses (cont. 5)

  - dropped_compat_plugin_params: array of string. Parameters the compat plugin dropped because the model does not support them
  - dropped_unsupported_tools: array of string. Tool types removed because the target model does not support them
  - provider_response_headers: object, map of string to string. The provider's HTTP response headers, without transport-level headers
  - passthrough_path: string. Provider path of a passthrough request

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /v1/containers

Create a container

Creates a new container for storing files and data.

Operation ID: createContainer. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/containers: request body

Required: yes.

Content type: application/json. Schema: object

- provider: ModelProvider, required. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
- name: string, required. Name of the container
- expires_after: object. Expiration configuration for a container
  - anchor: string. The anchor point for expiration (e.g., "last_active_at")
  - minutes: integer. Number of minutes after anchor point
- file_ids: array of string. IDs of existing files to copy into this container
- memory_limit: string. Memory limit for the container (e.g., "1g", "4g")
- metadata: object, map of string to string. User-provided metadata

## POST /v1/containers: responses

Response 200: Successful response

Content type: application/json. Schema: object
