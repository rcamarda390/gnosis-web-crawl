---
title: "PydanticAI Integration: POST /pydanticai/v1/embeddings: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use PydanticAI Integration: POST /pydanticai/v1/embeddings: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-30.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-32.md
---

# PydanticAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use PydanticAI Integration: POST /pydanticai/v1/embeddings: request body.

## POST /pydanticai/v1/embeddings: request body

Required: yes.

Content type: application/json. Schema: OpenAIEmbeddingRequest

- model: string, required. Model identifier
- input: one of: string, array of string, required. Input text to embed
- encoding_format: string. One of: float, base64
- dimensions: integer. Number of dimensions for the embedding
- user: string
- fallbacks: array of string

## POST /pydanticai/v1/embeddings: responses

Response 200: Successful response

Content type: application/json. Schema: EmbeddingResponse

## POST /pydanticai/v1/embeddings: responses (cont. 1)

- data: array of object
  - index: integer. Index of the input this vector belongs to
  - object: string
  - modality: string. Set only when the provider returns one vector per modality for a single input (Vertex multimodalembedding@001). Absent when a single unified vector is returned.. One of: text, image, video, audio
  - video_segment: object. Time range this video embedding covers. Present only when modality is video.
    - start_offset_sec: integer
    - end_offset_sec: integer
  - encoding_format: string. Set when the provider returns several representations of the same input (Cohere embedding_types), since int8/binary and uint8/ubinary are otherwise indistinguishable once decoded.. One of: float, int8, uint8, binary, ubinary, base64
  - embedding: one of: string, array of number, array of array of number, array of integer
- model: string
- object: string
- usage: BifrostLLMUsage. Token usage information
  - prompt_tokens: integer. Total input tokens including any prompt-cache tokens (read + write). Subtract prompt_tokens_details.cached_read_tokens and prompt_tokens_details.cached_write_tokens to get the non-cached portion.
  - prompt_tokens_details: ChatPromptTokensDetails
    - text_tokens: integer
    - audio_tokens: integer
    - image_tokens: integer
    - cached_read_tokens: integer. Tokens served from the prompt cache (cache hit). These tokens are already included in prompt_tokens and are billed at the reduced cache-read rate. Populated for all providers that support prompt caching (Anthropic, Bedrock, OpenAI, Gemini, xAI, etc.).
    - cached_write_tokens: integer. Tokens written to the prompt cache on this request (cache creation / write). These tokens are already included in prompt_tokens and are billed at the cache-creation rate. Populated for providers that separately report cache write tokens (Anthropic, Bedrock).
  - completion_tokens: integer. Number of output/completion tokens generated.
