---
title: "Audio"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#audio
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Audio."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-audio-2.md
---

# Audio

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#audio · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Audio.

Speech synthesis and transcription

Operations: 2.

## POST /v1/audio/speech

Create speech

Generates audio from the input text. Returns audio data or streams via SSE.

Operation ID: createSpeech. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/audio/speech: request body

Required: yes.

Content type: application/json. Schema: SpeechRequest

- model: string, required. Model in provider/model format
- input: string, required. Text to convert to speech
- fallbacks: array of string
- stream_format: string. Set to "sse" to enable streaming. One of: sse
- voice: one of: string, array of object, required
  - variant 2: array of object
    - speaker: string, required
    - voice: string, required
- instructions: string
- response_format: string. One of: mp3, opus, aac, flac, wav, pcm
- speed: number
- language_code: string
- pronunciation_dictionary_locators: array of object
  - pronunciation_dictionary_id: string, required
  - version_id: string
- enable_logging: boolean
- optimize_streaming_latency: boolean
- with_timestamps: boolean

## POST /v1/audio/speech: responses

Response 200: Successful response

Content type: audio/mpeg. Schema: string (binary)
Content type: application/json. Schema: SpeechResponse

## POST /v1/audio/speech: responses (cont. 1)

- audio: string (byte). Audio data (binary)
- usage: object
  - input_tokens: integer
  - output_tokens: integer
  - total_tokens: integer
- alignment: object
  - character_start_times_seconds: array of number
  - character_end_times_seconds: array of number
  - characters: array of string
- normalized_alignment: object
  - character_start_times_seconds: array of number
  - character_end_times_seconds: array of number
  - characters: array of string
- audio_base64: string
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
