---
title: "Prompt Repository: POST /api/prompt-repo/prompts/{id}/sessions"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#prompt-repository
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Prompt Repository: POST /api/prompt-repo/prompts/{id}/sessions."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-prompt-repository.md
  - by-subject/bifrost-api/general/bifrost-api-prompt-repository-5.md
  - by-subject/bifrost-api/general/bifrost-api-prompt-repository-7.md
---

# Prompt Repository

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#prompt-repository · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Prompt Repository: POST /api/prompt-repo/prompts/{id}/sessions.

## POST /api/prompt-repo/prompts/{id}/sessions

Create prompt session

Creates a new playground session for a prompt.

Operation ID: createPromptSession. Auth: ManagementBearerAuth or BasicAuth.

### POST /api/prompt-repo/prompts/{id}/sessions: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Prompt ID |

### POST /api/prompt-repo/prompts/{id}/sessions: request body

Required: yes.

Content type: application/json. Schema: object
When version_id is set, messages are copied from that version, and provider, model, model_params and variable keys default to the version's values when omitted.

- name: string
- version_id: integer. Fork from this version
- messages: array of object
- model_params: object
- provider: string
- model: string
- variables: object, map of string to string. Template variable values keyed by variable name.

### POST /api/prompt-repo/prompts/{id}/sessions: responses

Response 200: Session created

Content type: application/json. Schema: object

- session: object. Prompt playground session
  - id: integer. Auto-increment session ID
  - prompt_id: string
  - version_id: integer, nullable. Version this session was forked from
  - name: string
  - model_params: object. Model parameters (flexible JSON object)
  - provider: string
  - model: string
  - created_at: string (date-time)
  - updated_at: string (date-time)
  - messages: array of object
    - id: integer
    - order_index: integer
    - message: object. Opaque message content (JSON)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/prompt-repo/prompts/{id}/versions

List prompt versions

Returns all versions for a prompt.

Operation ID: listPromptVersions. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/prompt-repo/prompts/{id}/versions: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Prompt ID |

### GET /api/prompt-repo/prompts/{id}/versions: responses

Response 200: Successful response

Content type: application/json. Schema: object

- versions: array of object
  - id: integer. Auto-increment version ID
  - prompt_id: string
  - version_number: integer
  - commit_message: string
  - model_params: object. Model parameters (flexible JSON object)
  - provider: string
  - model: string
  - is_latest: boolean
  - created_at: string (date-time)
  - messages: array of object
    - id: integer
    - order_index: integer
    - message: object. Opaque message content (JSON)

Response 500: Internal server error. Schema: BifrostError

## POST /api/prompt-repo/prompts/{id}/versions

Create prompt version

Creates a new version for a prompt.

Operation ID: createPromptVersion. Auth: ManagementBearerAuth or BasicAuth.

### POST /api/prompt-repo/prompts/{id}/versions: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Prompt ID |

### POST /api/prompt-repo/prompts/{id}/versions: request body

Required: yes.

Content type: application/json. Schema: object

- commit_message: string
- messages: array of object. Array of message objects
- model_params: object
- provider: string
- model: string
- variables: object, map of string to string. Template variables. Only the keys are stored on the version; values are discarded.

### POST /api/prompt-repo/prompts/{id}/versions: responses

Response 200: Version created

Content type: application/json. Schema: object

- version: object. Prompt version (immutable snapshot)
  - id: integer. Auto-increment version ID
  - prompt_id: string
  - version_number: integer
  - commit_message: string
  - model_params: object. Model parameters (flexible JSON object)
  - provider: string
  - model: string
  - is_latest: boolean
  - created_at: string (date-time)
  - messages: array of object
    - id: integer
    - order_index: integer
    - message: object. Opaque message content (JSON)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
