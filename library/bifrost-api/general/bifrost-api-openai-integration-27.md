---
title: "OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 11)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 11)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-26.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-28.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 11).

## POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 11)

    - text: string, required
  - encrypted_content: string
- content_index: integer
- item_id: string
- part: object
  - type: string, required. One of: input_text, input_image, input_file, input_audio, output_text, refusal, reasoning_text
  - file_id: string
  - text: string
  - signature: string
  - image_url: string
  - detail: string
  - file_data: string
  - file_url: string
  - filename: string
  - file_type: string
  - input_audio: object
    - format: string, required. One of: mp3, wav
    - data: string, required
  - annotations: array of object
    - type: string. One of: file_citation, url_citation, container_file_citation, file_path
    - index: integer
    - file_id: string
    - text: string
    - start_index: integer
    - end_index: integer
    - filename: string
    - title: string
    - url: string
    - container_id: string
  - logprobs: array of object
    - bytes: array of integer
    - logprob: number
    - token: string
    - top_logprobs: array of object
      - bytes: array of integer
      - logprob: number
      - token: string
  - refusal: string
  - cache_control: CacheControl. Cache control settings for content blocks
    - (fields of CacheControl listed above)
- delta: string
- signature: string
- logprobs: array of object
  - bytes: array of integer
  - logprob: number
  - token: string
  - top_logprobs: array of object
    - bytes: array of integer
    - logprob: number
    - token: string
- text: string
- refusal: string
- arguments: string
- partial_image_b64: string
- partial_image_index: integer
- annotation: object
  - type: string. One of: file_citation, url_citation, container_file_citation, file_path
  - index: integer
  - file_id: string
  - text: string
  - start_index: integer
  - end_index: integer
  - filename: string
  - title: string
  - url: string
  - container_id: string
- annotation_index: integer
- code: string
- message: string
- param: string

## POST /openai/openai/deployments/{deployment-id}/responses: responses (cont. 12)

- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - (fields of BifrostResponseExtraFields listed above)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /openai/v1/audio/speech

Create speech (OpenAI TTS)

Generates audio from text using OpenAI TTS.
Supports streaming via SSE when stream_format is set to 'sse'.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/audio/speech).

Operation ID: openaiCreateSpeech. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/v1/audio/speech: request body

Required: yes.

Content type: application/json. Schema: OpenAISpeechRequest

- model: string, required. Model identifier (e.g., tts-1, tts-1-hd)
- input: string, required. Text to convert to speech
- voice: string. Voice to use. One of: alloy, echo, fable, onyx, nova, shimmer
- response_format: string. One of: mp3, opus, aac, flac, wav, pcm
- speed: number
- stream_format: string. Set to 'sse' for streaming. One of: sse
- fallbacks: array of string
