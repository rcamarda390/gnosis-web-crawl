---
title: "OpenAI Integration: GET /openai/v1/containers/{container_id}/files/{file_id}/content"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: GET /openai/v1/containers/{container_id}/files/{file_id}/content."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-70.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-72.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: GET /openai/v1/containers/{container_id}/files/{file_id}/content.

## GET /openai/v1/containers/{container_id}/files/{file_id}/content

Get file content from container (OpenAI format)

Downloads the content of a file from a container.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/containers/{container_id}/files/{file_id}/content).

Operation ID: openaiGetContainerFileContent. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /openai/v1/containers/{container_id}/files/{file_id}/content: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| container_id | path | yes | string | Container ID |
| file_id | path | yes | string | File ID |
| provider | query | no | string | Provider for the container (defaults to openai) |

### GET /openai/v1/containers/{container_id}/files/{file_id}/content: responses

Response 200: Successful response

Content type: application/octet-stream. Schema: string (binary)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /openai/v1/decisions

Evaluate a decision (OpenAI format)

OpenAI's Decisions API: asks an ordered list of questions about an input
and returns one answer per question, in order. Any decision model can
answer: OpenAI's decisions models such as gpt-6-luna, Typesafe's jev
models, or any chat model through structured output. The request is
OpenAI's: a top-level state and a field a question, choice, or level
does not define (such as criteria) are rejected rather than
translated, while other top-level fields are forwarded unchanged.
Answers come back in OpenAI's response shape, with name: null for a
question sent without a name, plus Bifrost's extra_fields as on the
other OpenAI routes; when raw responses are enabled and OpenAI served
the request, OpenAI's own response body is returned instead.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/decisions).

Operation ID: openaiCreateDecision. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/v1/decisions: request body

Required: yes.

Content type: application/json. Schema: OpenAIDecisionRequest
OpenAI's Decisions request. A field OpenAI's question, choice, or level does not define (such as Typesafe's criteria), instructions that are neither a string nor a list of parts, a top-level state, and a structured or null input are rejected with a 400; any other top-level field is forwarded to the provider unchanged, so a field a newer SDK sends still reaches it.
