---
title: "Providers: GET /api/models/details: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: GET /api/models/details: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-4.md
  - by-subject/bifrost-api/general/bifrost-api-providers-6.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: GET /api/models/details: responses.

## GET /api/models/details: responses

Response 200: Successful response

Content type: application/json. Schema: object
List model details response

- models: array of object
  - name: string
  - provider: string
  - context_length: integer
  - max_input_tokens: integer
  - max_output_tokens: integer
  - input_cost_per_token: number (double)
  - output_cost_per_token: number (double)
  - cache_creation_input_token_cost: number (double)
  - cache_read_input_token_cost: number (double)
  - architecture: object
    - modality: string
    - tokenizer: string
    - instruct_type: string
    - input_modalities: array of string
    - output_modalities: array of string
  - additional_attributes: object, map of string to string
  - accessible_by_keys: array of string
- total: integer

Response 500: Internal server error. Schema: BifrostError

## GET /api/models/newest

List newest models per provider

Returns each requested provider's newest models, ordered by the creation
time the provider last reported in its model list. Times come from the
cached model catalog; providers are not polled. Times are compared only
within one provider. Models without a time come last, and deprecated
models are left out. A virtual key on the request scopes the listing the
same way it scopes GET /api/models.

Operation ID: listNewestModels. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/models/newest: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| providers | query | yes | string | Comma-separated providers, in the order they are returned |
| limit | query | no | integer | Models per provider Default: 3 |
| keys | query | no | string | Comma-separated provider key IDs to filter models accessible by those keys |

### GET /api/models/newest: responses

Response 200: Successful response

Content type: application/json. Schema: object

- models: array of object, required
  - name: string, required
  - provider: string, required
  - created: integer (int64), required. Provider-reported creation time in Unix seconds, or 0 when none

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/models/parameters

Get model parameters

Returns the available parameter definitions for a model. The model ID is resolved against the model-parameters catalog with fallbacks, so provider-qualified IDs returned by /v1/models (e.g. "openai/gpt-4o", "openrouter/openai/gpt-4o") and bare aliases of provider-qualified catalog entries resolve to the same record as the stored key.

Operation ID: getModelParameters. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/models/parameters: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| model | query | yes | string | Model ID to get parameters for; provider-qualified IDs are resolved automatically |

### GET /api/models/parameters: responses

Response 200: Successful response

Content type: application/json. Schema: object

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/providers

List all providers

Returns a list of all configured providers with their configurations and status.

Operation ID: listProviders. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/providers: responses

Response 200: Successful response

Content type: application/json. Schema: ListProvidersResponse
List providers response
