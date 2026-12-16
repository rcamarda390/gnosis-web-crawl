---
title: "OpenAI Integration: DELETE /openai/v1/files/{file_id}: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: DELETE /openai/v1/files/{file_id}: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-87.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-89.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: DELETE /openai/v1/files/{file_id}: responses (cont. 4).

## DELETE /openai/v1/files/{file_id}: responses (cont. 4)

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

## GET /openai/v1/files/{file_id}/content

Get file content (OpenAI format)

Retrieves the content of an uploaded file.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/files/{file_id}/content).

Operation ID: openaiGetFileContent. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /openai/v1/files/{file_id}/content: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| file_id | path | yes | string | File ID |
| provider | query | no | string | Provider for the file |

### GET /openai/v1/files/{file_id}/content: responses

Response 200: Successful response

Content type: application/octet-stream. Schema: string (binary)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /openai/v1/images/generations

Create image

Generates images from text prompts using OpenAI-compatible format.

Note: Azure OpenAI deployments are also supported via the Azure integration endpoint.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/images/generations).

Operation ID: openaiCreateImage. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/v1/images/generations: request body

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
