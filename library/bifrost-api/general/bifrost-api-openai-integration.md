---
title: "OpenAI Integration"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-2.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration.

OpenAI-compatible API endpoints (/openai/*)

Operations: 52.

## POST /openai/openai/deployments/{deployment-id}/audio/speech

Create speech (Azure OpenAI TTS)

Operation ID: azureCreateSpeech. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/openai/deployments/{deployment-id}/audio/speech: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| deployment-id | path | yes | string | Azure deployment ID |
| api-version | query | no | string |  |

## POST /openai/openai/deployments/{deployment-id}/audio/speech: request body

Required: yes.

Content type: application/json. Schema: OpenAISpeechRequest

- model: string, required. Model identifier (e.g., tts-1, tts-1-hd)
- input: string, required. Text to convert to speech
- voice: string. Voice to use. One of: alloy, echo, fable, onyx, nova, shimmer
- response_format: string. One of: mp3, opus, aac, flac, wav, pcm
- speed: number
- stream_format: string. Set to 'sse' for streaming. One of: sse
- fallbacks: array of string

## POST /openai/openai/deployments/{deployment-id}/audio/speech: responses

Response 200: Successful response

Content type: audio/mpeg, audio/opus, audio/aac, audio/flac. Schema: string (binary)
Content type: text/event-stream. Schema: object

- type: string. One of: speech.audio.delta, speech.audio.done
- audio: string (byte)
- usage: object
  - input_tokens: integer
  - output_tokens: integer
  - total_tokens: integer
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
