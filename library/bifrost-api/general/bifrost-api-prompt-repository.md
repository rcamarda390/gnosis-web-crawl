---
title: "Prompt Repository"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#prompt-repository
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Prompt Repository."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-prompt-repository-2.md
---

# Prompt Repository

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#prompt-repository · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Prompt Repository.

Operations: 21.

## GET /api/prompt-repo/folders

List folders

Returns all prompt folders.

Operation ID: listFolders. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/prompt-repo/folders: responses

Response 200: Successful response

Content type: application/json. Schema: object

- folders: array of object
  - id: string. Unique folder ID (UUID)
  - name: string
  - description: string, nullable
  - created_at: string (date-time)
  - updated_at: string (date-time)
  - prompts_count: integer. Number of prompts in this folder (virtual field)

Response 500: Internal server error. Schema: BifrostError

## POST /api/prompt-repo/folders

Create folder

Creates a new prompt folder.

Operation ID: createFolder. Auth: ManagementBearerAuth or BasicAuth.

### POST /api/prompt-repo/folders: request body

Required: yes.

Content type: application/json. Schema: object

- name: string, required
- description: string

### POST /api/prompt-repo/folders: responses

Response 200: Folder created

Content type: application/json. Schema: object

- folder: object. Prompt folder
  - id: string. Unique folder ID (UUID)
  - name: string
  - description: string, nullable
  - created_at: string (date-time)
  - updated_at: string (date-time)
  - prompts_count: integer. Number of prompts in this folder (virtual field)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/prompt-repo/folders/{id}

Get folder

Returns a folder by ID.

Operation ID: getFolder. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/prompt-repo/folders/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string |  |

### GET /api/prompt-repo/folders/{id}: responses

Response 200: Successful response

Content type: application/json. Schema: object

- folder: object. Prompt folder
  - id: string. Unique folder ID (UUID)
  - name: string
  - description: string, nullable
  - created_at: string (date-time)
  - updated_at: string (date-time)
  - prompts_count: integer. Number of prompts in this folder (virtual field)

Response 404: Folder not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## PUT /api/prompt-repo/folders/{id}

Update folder

Updates a folder's name or description.

Operation ID: updateFolder. Auth: ManagementBearerAuth or BasicAuth.

### PUT /api/prompt-repo/folders/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string |  |

### PUT /api/prompt-repo/folders/{id}: request body

Required: yes.

Content type: application/json. Schema: object

- name: string
- description: string, nullable

### PUT /api/prompt-repo/folders/{id}: responses

Response 200: Folder updated

Content type: application/json. Schema: object

- folder: object. Prompt folder
  - id: string. Unique folder ID (UUID)
  - name: string
  - description: string, nullable
  - created_at: string (date-time)
  - updated_at: string (date-time)
  - prompts_count: integer. Number of prompts in this folder (virtual field)

Response 400: Bad request. Schema: BifrostError

Response 404: Folder not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/prompt-repo/folders/{id}

Delete folder

Deletes a folder and cascades to contained prompts.

Operation ID: deleteFolder. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/prompt-repo/folders/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string |  |

### DELETE /api/prompt-repo/folders/{id}: responses

Response 200: Folder deleted

Content type: application/json. Schema: MessageResponse
Simple message response

- message: string

Response 404: Folder not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/prompt-repo/prompts

List prompts

Returns all prompts, optionally filtered by folder.

Operation ID: listPrompts. Auth: ManagementBearerAuth or BasicAuth.
