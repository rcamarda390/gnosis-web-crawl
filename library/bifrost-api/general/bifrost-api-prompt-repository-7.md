---
title: "Prompt Repository: GET /api/prompt-repo/sessions/{id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#prompt-repository
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Prompt Repository: GET /api/prompt-repo/sessions/{id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-prompt-repository.md
  - by-subject/bifrost-api/general/bifrost-api-prompt-repository-6.md
  - by-subject/bifrost-api/general/bifrost-api-prompt-repository-8.md
---

# Prompt Repository

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#prompt-repository · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Prompt Repository: GET /api/prompt-repo/sessions/{id}.

## GET /api/prompt-repo/sessions/{id}

Get prompt session

Returns a specific session by ID.

Operation ID: getPromptSession. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/prompt-repo/sessions/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | integer | Session ID |

### GET /api/prompt-repo/sessions/{id}: responses

Response 200: Successful response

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

Response 404: Session not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## PUT /api/prompt-repo/sessions/{id}

Update prompt session

Updates a session's messages, model params, etc.

Operation ID: updatePromptSession. Auth: ManagementBearerAuth or BasicAuth.

### PUT /api/prompt-repo/sessions/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | integer | Session ID |

### PUT /api/prompt-repo/sessions/{id}: request body

Required: yes.

Content type: application/json. Schema: object
messages, model_params, provider and model replace the stored values (omitting one clears it). An empty name keeps the current name; variables are replaced only when present.

- name: string
- messages: array of object
- model_params: object
- provider: string
- model: string
- variables: object, map of string to string. Template variable values keyed by variable name.

### PUT /api/prompt-repo/sessions/{id}: responses

Response 200: Session updated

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

## DELETE /api/prompt-repo/sessions/{id}

Delete prompt session

Deletes a specific session.

Operation ID: deletePromptSession. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/prompt-repo/sessions/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | integer | Session ID |

### DELETE /api/prompt-repo/sessions/{id}: responses

Response 200: Session deleted

Content type: application/json. Schema: MessageResponse
Simple message response

- message: string

Response 404: Session not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
