---
title: "Prompt Repository: PUT /api/prompt-repo/prompts/{id}: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#prompt-repository
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Prompt Repository: PUT /api/prompt-repo/prompts/{id}: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-prompt-repository.md
  - by-subject/bifrost-api/general/bifrost-api-prompt-repository-4.md
  - by-subject/bifrost-api/general/bifrost-api-prompt-repository-6.md
---

# Prompt Repository

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#prompt-repository · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Prompt Repository: PUT /api/prompt-repo/prompts/{id}: responses (cont. 1).

## PUT /api/prompt-repo/prompts/{id}: responses (cont. 1)

- prompt: object. Prompt
  - id: string. Unique prompt ID (UUID)
  - name: string
  - folder_id: string, nullable
  - folder: object. Prompt folder
    - id: string. Unique folder ID (UUID)
    - name: string
    - description: string, nullable
    - created_at: string (date-time)
    - updated_at: string (date-time)
    - prompts_count: integer. Number of prompts in this folder (virtual field)
  - created_at: string (date-time)
  - updated_at: string (date-time)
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
  - sessions: array of object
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
  - latest_version: object. Prompt version (immutable snapshot)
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

## PUT /api/prompt-repo/prompts/{id}: responses (cont. 2)

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/prompt-repo/prompts/{id}

Delete prompt

Deletes a prompt and all its versions and sessions.

Operation ID: deletePrompt. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/prompt-repo/prompts/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string |  |

### DELETE /api/prompt-repo/prompts/{id}: responses

Response 200: Prompt deleted

Content type: application/json. Schema: MessageResponse
Simple message response

- message: string

Response 404: Prompt not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/prompt-repo/prompts/{id}/sessions

List prompt sessions

Returns all sessions for a prompt.

Operation ID: listPromptSessions. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/prompt-repo/prompts/{id}/sessions: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Prompt ID |

### GET /api/prompt-repo/prompts/{id}/sessions: responses

Response 200: Successful response

Content type: application/json. Schema: object

- sessions: array of object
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

Response 500: Internal server error. Schema: BifrostError
