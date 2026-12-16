---
title: "Anthropic Integration: GET /anthropic/v1/models"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Anthropic Integration: GET /anthropic/v1/models."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration.md
  - by-subject/bifrost-api/general/bifrost-api-anthropic-integration-10.md
---

# Anthropic Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#anthropic-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Anthropic Integration: GET /anthropic/v1/models.

## GET /anthropic/v1/models

List models (Anthropic format)

Lists available models in Anthropic format.

Operation ID: anthropicListModels. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /anthropic/v1/models: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| limit | query | no | integer | Maximum number of models to return |
| before_id | query | no | string | Return models before this ID |
| after_id | query | no | string | Return models after this ID |

### GET /anthropic/v1/models: responses

Response 200: Successful response

Content type: application/json. Schema: AnthropicListModelsResponse

- data: array of object
  - id: string. Model identifier
  - type: string. Default: "model"
  - display_name: string. Human-readable name. A catalog display_name attribute wins over the provider name.
  - description: string. Short description from the catalog description attribute or the provider. Omitted when empty.
  - created_at: string (date-time)
- has_more: boolean
- first_id: string
- last_id: string

Response 400: Bad request

Content type: application/json. Schema: object

- type: string. Default: "error"
- error: object
  - type: string. Error type (e.g., invalid_request_error, api_error)
  - message: string. Error message

Response 500: Internal server error

Content type: application/json. Schema: object

- type: string. Default: "error"
- error: object
  - type: string. Error type (e.g., invalid_request_error, api_error)
  - message: string. Error message
