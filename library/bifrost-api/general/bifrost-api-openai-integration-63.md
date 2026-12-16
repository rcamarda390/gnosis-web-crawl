---
title: "OpenAI Integration: GET /openai/v1/containers/{container_id}/files: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: GET /openai/v1/containers/{container_id}/files: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-62.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-64.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: GET /openai/v1/containers/{container_id}/files: responses (cont. 4).

## GET /openai/v1/containers/{container_id}/files: responses (cont. 4)

      - guardrail_provider: string
      - action: string
      - reason: string
      - judge_provider: string
      - judge_model: string
      - judge_request_type: string
      - prompt_tokens: integer
      - prompt_tokens_details: object
      - completion_tokens: integer
      - completion_tokens_details: object
      - total_tokens: integer
    - detections: array of BifrostGuardrailDetection. Guardrail matches. Enforced rules record detect-only matches; output-monitor rules record every match they see, with the action enforcement would have taken.
      - phase: string. Phase the match was found in (input, output, or mcp-<source>)
      - rule_id: integer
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

## POST /openai/v1/containers/{container_id}/files

Create file in container (OpenAI format)

Creates a new file in a container. You can either upload file content directly
via multipart/form-data or reference an existing file by its ID.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/containers/{container_id}/files).

Operation ID: openaiCreateContainerFile. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/v1/containers/{container_id}/files: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| container_id | path | yes | string | Container ID |
| provider | query | no | string | Provider for the container (defaults to openai) |

## POST /openai/v1/containers/{container_id}/files: request body

Required: yes.

Content type: multipart/form-data. Schema: object
Request to create a file in a container via multipart upload

- file: string (binary). The file content to upload
- file_path: string. Optional path for the file within the container
Content type: application/json. Schema: object
Request to create a file in a container by referencing an existing file

- file_id: string, required. The ID of an existing file to copy into the container
- file_path: string. Optional path for the file within the container
