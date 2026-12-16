---
title: "Prompt Repository: GET /api/prompt-repo/prompts: parameters"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#prompt-repository
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Prompt Repository: GET /api/prompt-repo/prompts: parameters."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-prompt-repository.md
  - by-subject/bifrost-api/general/bifrost-api-prompt-repository-3.md
---

# Prompt Repository

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#prompt-repository · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Prompt Repository: GET /api/prompt-repo/prompts: parameters.

## GET /api/prompt-repo/prompts: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| folder_id | query | no | string | Filter by folder ID |

## GET /api/prompt-repo/prompts: responses

Response 200: Successful response

Content type: application/json. Schema: object

## GET /api/prompt-repo/prompts: responses (cont. 1)

- prompts: array of object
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

## GET /api/prompt-repo/prompts: responses (cont. 2)

Response 500: Internal server error. Schema: BifrostError

## POST /api/prompt-repo/prompts

Create prompt

Creates a new prompt.

Operation ID: createPrompt. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/prompt-repo/prompts: request body

Required: yes.

Content type: application/json. Schema: object

- name: string, required
- folder_id: string

## POST /api/prompt-repo/prompts: responses

Response 200: Prompt created

Content type: application/json. Schema: object
