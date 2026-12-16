---
title: "OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/embeddings: responses (cont. 6)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/embeddings: responses (cont. 6)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-17.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-19.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/openai/deployments/{deployment-id}/embeddings: responses (cont. 6).

## POST /openai/openai/deployments/{deployment-id}/embeddings: responses (cont. 6)

  - dropped_compat_plugin_params: array of string. Parameters the compat plugin dropped because the model does not support them
  - dropped_unsupported_tools: array of string. Tool types removed because the target model does not support them
  - provider_response_headers: object, map of string to string. The provider's HTTP response headers, without transport-level headers
  - passthrough_path: string. Provider path of a passthrough request

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /openai/openai/deployments/{deployment-id}/images/generations

Create image (Azure OpenAI)

Generates images from text prompts using Azure OpenAI deployment.

Operation ID: azureCreateImage. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/openai/deployments/{deployment-id}/images/generations: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| deployment-id | path | yes | string | Azure deployment ID |
| api-version | query | no | string | Azure API version |

## POST /openai/openai/deployments/{deployment-id}/images/generations: request body

Required: yes.

Content type: application/json. Schema: object

- model: string, required. Model identifier
- prompt: string, required. Text prompt to generate image
- n: integer. Number of images to generate. Default: 1
- size: string. Size of the generated image. One of: 256x256, 512x512, 1024x1024, 1792x1024, 1024x1792, 1536x1024, 1024x1536, auto
- quality: string. Quality of the generated image. One of: standard, hd
- style: string. Style of the generated image. One of: natural, vivid
- response_format: string. Format of the response. This parameter is not supported for streaming requests.. One of: url, b64_json. Default: "url"
- user: string. User identifier for tracking
- stream: boolean. Whether to stream the response. When true, images are sent as base64 chunks via SSE.. Default: false
- fallbacks: array of string. Fallback models to try if primary model fails

## POST /openai/openai/deployments/{deployment-id}/images/generations: responses

Response 200: Successful response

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
