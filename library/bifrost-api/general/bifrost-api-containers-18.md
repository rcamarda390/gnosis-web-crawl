---
title: "Containers: GET /v1/containers/{container_id}/files/{file_id}: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#containers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Containers: GET /v1/containers/{container_id}/files/{file_id}: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-containers.md
  - by-subject/bifrost-api/general/bifrost-api-containers-17.md
  - by-subject/bifrost-api/general/bifrost-api-containers-19.md
---

# Containers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#containers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Containers: GET /v1/containers/{container_id}/files/{file_id}: responses (cont. 3).

## GET /v1/containers/{container_id}/files/{file_id}: responses (cont. 3)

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
  - dropped_compat_plugin_params: array of string. Parameters the compat plugin dropped because the model does not support them
  - dropped_unsupported_tools: array of string. Tool types removed because the target model does not support them
  - provider_response_headers: object, map of string to string. The provider's HTTP response headers, without transport-level headers
  - passthrough_path: string. Provider path of a passthrough request

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /v1/containers/{container_id}/files/{file_id}

Delete a file from a container

Deletes a file from a container.

Operation ID: deleteContainerFile. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## DELETE /v1/containers/{container_id}/files/{file_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| container_id | path | yes | string | The ID of the container |
| file_id | path | yes | string | The ID of the file to delete |
| provider | query | yes | ModelProvider | The provider of the container One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox |
