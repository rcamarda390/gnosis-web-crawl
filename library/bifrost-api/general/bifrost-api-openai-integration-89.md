---
title: "OpenAI Integration: POST /openai/v1/images/generations: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/v1/images/generations: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-88.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-90.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/v1/images/generations: responses.

## POST /openai/v1/images/generations: responses

Response 200: Successful response. Returns JSON for non-streaming requests, or Server-Sent Events (SSE) stream when stream=true. When streaming, each event contains a chunk of the image as base64 data, with the final event having type image_generation.completed.

Content type: application/json. Schema: object

- created: integer (int64). Unix timestamp when the image was created
- data: array of object. Array of generated images
  - id: string. Provider-side asset identifier, when one is assigned. Providers that accept their own asset IDs as inputs (e.g. Runware) allow this to be fed straight into a follow-up task.
  - url: string (uri). URL of the generated image
  - b64_json: string. Base64-encoded image data
  - revised_prompt: string. Revised prompt used for generation
  - index: integer. Index of this image
  - detections: array of object. Regions located by a masking or segmentation operation
    - x_min: integer
    - y_min: integer
    - x_max: integer
    - y_max: integer
- background: string. Background type used
- output_format: string. Output format used
- quality: string. Quality setting used
- size: string. Size setting used
- usage: object
  - input_tokens: integer. Number of input tokens
  - input_tokens_details: object
    - image_tokens: integer. Tokens used for images
    - text_tokens: integer. Tokens used for text
  - total_tokens: integer. Total tokens used
  - output_tokens: integer. Number of output tokens
  - output_tokens_details: object
    - image_tokens: integer. Tokens used for images
    - text_tokens: integer. Tokens used for text
Content type: text/event-stream. Schema: object
Streaming response chunk for image generation (OpenAI format). Sent via Server-Sent Events (SSE) when stream=true.

## POST /openai/v1/images/generations: responses (cont. 1)

- type: string. Type of stream event. One of: image_generation.partial_image, image_generation.completed, error
- b64_json: string. Base64-encoded chunk of image data
- partial_image_index: integer. Index of the partial image chunk
- sequence_number: integer. Ordering index for stream chunks
- created_at: integer (int64). Timestamp when chunk was created
- size: string. Size of the generated image
- quality: string. Quality setting used
- background: string. Background type used
- output_format: string. Output format used
- usage: object. Token usage (usually in final chunk)
  - input_tokens: integer. Number of input tokens
  - input_tokens_details: object
    - image_tokens: integer. Tokens used for images
    - text_tokens: integer. Tokens used for text
  - total_tokens: integer. Total tokens used
  - output_tokens: integer. Number of output tokens
  - output_tokens_details: object
    - image_tokens: integer. Tokens used for images
    - text_tokens: integer. Tokens used for text

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /openai/v1/models

List models (OpenAI format)

Lists available models in OpenAI format.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/models).

Operation ID: openaiListModels. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /openai/v1/models: responses

Response 200: Successful response

Content type: application/json. Schema: OpenAIListModelsResponse

- object: string. Default: "list"
- data: array of object
  - id: string. Model identifier
  - object: string. Default: "model"
  - owned_by: string
  - created: integer (int64)
  - active: boolean. GROQ-specific field
  - context_window: integer. GROQ-specific field

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
