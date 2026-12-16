---
title: "Prompt Repository: POST /api/prompt-repo/sessions/{id}/commit"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#prompt-repository
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Prompt Repository: POST /api/prompt-repo/sessions/{id}/commit."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-prompt-repository.md
  - by-subject/bifrost-api/general/bifrost-api-prompt-repository-7.md
  - by-subject/bifrost-api/general/bifrost-api-prompt-repository-9.md
---

# Prompt Repository

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#prompt-repository · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Prompt Repository: POST /api/prompt-repo/sessions/{id}/commit.

## POST /api/prompt-repo/sessions/{id}/commit

Commit session as version

Commits the current session state as a new prompt version.

Operation ID: commitPromptSession. Auth: ManagementBearerAuth or BasicAuth.

### POST /api/prompt-repo/sessions/{id}/commit: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | integer | Session ID |

### POST /api/prompt-repo/sessions/{id}/commit: request body

Required: yes.

Content type: application/json. Schema: object

- commit_message: string, required
- message_indices: array of integer. 0-based indices of session messages to include in the version (duplicates ignored). Omit to include all messages.

### POST /api/prompt-repo/sessions/{id}/commit: responses

Response 200: Version created from session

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

## PUT /api/prompt-repo/sessions/{id}/rename

Rename prompt session

Renames a session.

Operation ID: renamePromptSession. Auth: ManagementBearerAuth or BasicAuth.

### PUT /api/prompt-repo/sessions/{id}/rename: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | integer | Session ID |

### PUT /api/prompt-repo/sessions/{id}/rename: request body

Required: yes.

Content type: application/json. Schema: object

- name: string, required

### PUT /api/prompt-repo/sessions/{id}/rename: responses

Response 200: Session renamed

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

## GET /api/prompt-repo/versions/{id}

Get prompt version

Returns a specific version by ID.

Operation ID: getPromptVersion. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/prompt-repo/versions/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | integer | Version ID |

### GET /api/prompt-repo/versions/{id}: responses

Response 200: Successful response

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

Response 404: Version not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
