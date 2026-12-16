---
title: "OpenAI Integration: POST /openai/v1/audio/transcriptions"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/v1/audio/transcriptions."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-29.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-31.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/v1/audio/transcriptions.

## POST /openai/v1/audio/transcriptions

Create transcription (OpenAI Whisper)

Transcribes audio into text using OpenAI Whisper.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/audio/transcriptions).

Operation ID: openaiCreateTranscription. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/v1/audio/transcriptions: request body

Required: yes.

Content type: multipart/form-data. Schema: OpenAITranscriptionRequest

- model: string, required. Model identifier (e.g., whisper-1)
- file: string (binary), required. Audio file to transcribe
- language: string. Language of the audio (ISO 639-1)
- prompt: string. Prompt to guide transcription
- response_format: string. One of: json, text, srt, verbose_json, vtt
- temperature: number
- timestamp_granularities: array of string
- stream: boolean
- fallbacks: array of string

## POST /openai/v1/audio/transcriptions: responses

Response 200: Successful response

Content type: application/json. Schema: TranscriptionResponse

## POST /openai/v1/audio/transcriptions: responses (cont. 1)

- duration: number
- language: string
- logprobs: array of object
  - token: string
  - logprob: number
  - bytes: array of integer
- segments: array of object
  - id: integer
  - seek: integer
  - start: number
  - end: number
  - text: string
  - tokens: array of integer
  - temperature: number
  - avg_logprob: number
  - compression_ratio: number
  - no_speech_prob: number
- task: string
- text: string
- usage: object
  - type: string. One of: tokens, duration
  - input_tokens: integer
  - input_token_details: object
    - text_tokens: integer
    - audio_tokens: integer
  - output_tokens: integer
  - total_tokens: integer
  - seconds: integer
- words: array of object
  - word: string
  - start: number
  - end: number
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
