---
title: "OpenAI Integration: POST /openai/v1/videos/{video_id}/remix"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/v1/videos/{video_id}/remix."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-123.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/v1/videos/{video_id}/remix.

## POST /openai/v1/videos/{video_id}/remix

Remix an existing video

Creates a new generation by remixing a prior video with new prompt parameters.

Operation ID: openaiRemixVideo. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /openai/v1/videos/{video_id}/remix: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| video_id | path | yes | string |  |

### POST /openai/v1/videos/{video_id}/remix: request body

Required: yes.

Content type: application/json. Schema: object
OpenAI video-remix request payload.

### POST /openai/v1/videos/{video_id}/remix: responses

Response 200: Successful response

Content type: application/json. Schema: object

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
