---
title: "OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/images/generations: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/images/generations: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-18.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-20.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/images/generations: responses (cont. 1).

## POST /openai/openai/deployments/{deployment-id}/images/generations: responses (cont. 1)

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

## GET /openai/openai/deployments/{deployment-id}/models

List models (Azure OpenAI)

Operation ID: azureListModels. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /openai/openai/deployments/{deployment-id}/models: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| deployment-id | path | yes | string | Azure deployment ID |
| api-version | query | no | string |  |

### GET /openai/openai/deployments/{deployment-id}/models: responses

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

## POST /openai/openai/deployments/{deployment-id}/responses

Create response (Azure OpenAI)

Operation ID: azureCreateResponse. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/openai/deployments/{deployment-id}/responses: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| deployment-id | path | yes | string | Azure deployment ID |
| api-version | query | no | string |  |
