---
title: "OpenAI Integration: GET /openai/v1/responses/{response_id}/input_items: responses (cont. 6)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: GET /openai/v1/responses/{response_id}/input_items: responses (cont. 6)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-122.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-124.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: GET /openai/v1/responses/{response_id}/input_items: responses (cont. 6).

## GET /openai/v1/responses/{response_id}/input_items: responses (cont. 6)

Response 500: Internal server error. Schema: BifrostError

## GET /openai/v1/videos

List video generations

Lists previously submitted video generation jobs.

Operation ID: openaiListVideos. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /openai/v1/videos: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| limit | query | no | integer |  |
| after | query | no | string |  |
| order | query | no | string | One of: asc, desc |

### GET /openai/v1/videos: responses

Response 200: Successful response

Content type: application/json. Schema: object
OpenAI video list payload.

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /openai/v1/videos

Create a video generation

Submits a video generation job using OpenAI's Videos API.
The request is multipart/form-data and may include reference images.

Operation ID: openaiCreateVideo. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /openai/v1/videos: request body

Required: yes.

Content type: multipart/form-data. Schema: object

- model: string, required. Video model identifier (e.g. sora-1.0).
- prompt: string, required. Natural-language description of the requested video.
- size: string. Output resolution (e.g. 1024x1024).
- seconds: integer. Target duration in seconds.
- input_reference: string (binary). Optional reference image used to seed generation.

### POST /openai/v1/videos: responses

Response 200: Successful response

Content type: application/json. Schema: object
OpenAI video generation job payload.

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /openai/v1/videos/{video_id}

Retrieve a video generation

Returns metadata for a previously submitted video generation job.

Operation ID: openaiRetrieveVideo. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /openai/v1/videos/{video_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| video_id | path | yes | string |  |

### GET /openai/v1/videos/{video_id}: responses

Response 200: Successful response

Content type: application/json. Schema: object

Response 400: Bad request. Schema: BifrostError

Response 404: Video not found

Response 500: Internal server error. Schema: BifrostError

## DELETE /openai/v1/videos/{video_id}

Delete a video generation

Deletes a previously generated video.

Operation ID: openaiDeleteVideo. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### DELETE /openai/v1/videos/{video_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| video_id | path | yes | string |  |

### DELETE /openai/v1/videos/{video_id}: responses

Response 200: Successful response

Content type: application/json. Schema: object

Response 400: Bad request. Schema: BifrostError

Response 404: Video not found

Response 500: Internal server error. Schema: BifrostError

## GET /openai/v1/videos/{video_id}/content

Download generated video content

Streams the binary video bytes for a completed generation job.

Operation ID: openaiDownloadVideo. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /openai/v1/videos/{video_id}/content: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| video_id | path | yes | string |  |

### GET /openai/v1/videos/{video_id}/content: responses

Response 200: Raw video bytes

Content type: application/octet-stream, video/mp4. Schema: string (binary)

Response 404: Video not found

Response 500: Internal server error. Schema: BifrostError
