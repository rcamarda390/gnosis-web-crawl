---
title: "PydanticAI Integration: POST /pydanticai/cohere/v2/embed: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use PydanticAI Integration: POST /pydanticai/cohere/v2/embed: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-6.md
  - by-subject/bifrost-api/general/bifrost-api-pydanticai-integration-8.md
---

# PydanticAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#pydanticai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use PydanticAI Integration: POST /pydanticai/cohere/v2/embed: request body.

## POST /pydanticai/cohere/v2/embed: request body

Required: yes.

Content type: application/json. Schema: CohereEmbeddingRequest

- model: string, required. ID of an available embedding model
- input_type: string, required. Specifies the type of input passed to the model. Required for embedding models v3 and higher.
- texts: array of string. Array of strings to embed. Maximum 96 texts per call. At least one of texts, images, or inputs is required.
- images: array of string. Array of image data URIs for multimodal embedding. Maximum 1 image per call. Supports JPEG, PNG, WebP, GIF up to 5MB.
- inputs: array of object. Array of mixed text/image components for embedding. Maximum 96 per call.
  - content: array of object. Array of content blocks (reuses chat content blocks)
    - type: string, required. One of: text, image_url, thinking, document
    - text: string
    - image_url: object
      - url: string
    - thinking: string
    - document: object
      - data: object
      - id: string
- embedding_types: array of string. Specifies the return format types (float, int8, uint8, binary, ubinary, base64). Defaults to float if unspecified.
- output_dimension: integer. Number of dimensions for output embeddings (256, 512, 1024, 1536). Available only for embed-v4 and newer models.
- max_tokens: integer. Maximum tokens to embed per input before truncation.
- truncate: string. Handling for inputs exceeding token limits. Defaults to END.

## POST /pydanticai/cohere/v2/embed: responses

Response 200: Successful response

Content type: application/json. Schema: CohereEmbeddingResponse

- id: string. Response ID
- embeddings: object. Embedding data object with different types
  - float: array of array of number. Float embeddings
  - int8: array of array of integer. Int8 embeddings
  - uint8: array of array of integer. Uint8 embeddings
  - binary: array of array of integer. Binary embeddings
  - ubinary: array of array of integer. Unsigned binary embeddings
  - base64: array of string. Base64-encoded embeddings
- response_type: string. Response type (embeddings_floats, embeddings_by_type)
- texts: array of string. Original text entries
- images: array of object. Original image entries
  - width: integer. Width in pixels
  - height: integer. Height in pixels
  - format: string. Image format
  - bit_depth: integer. Bit depth
- meta: object. Metadata in embedding response
  - api_version: object. API version information
    - version: string. API version
    - is_deprecated: boolean. Deprecation status
    - is_experimental: boolean. Experimental status
  - billed_units: object
    - input_tokens: integer. Number of billed input tokens
    - output_tokens: integer. Number of billed output tokens
    - search_units: integer. Number of billed search units
    - classifications: integer. Number of billed classification units
  - tokens: object
    - input_tokens: integer. Number of input tokens used
    - output_tokens: integer. Number of output tokens produced
  - warnings: array of string. Any warnings

Response 400: Bad request. Schema: CohereError

Response 500: Internal server error. Schema: CohereError
