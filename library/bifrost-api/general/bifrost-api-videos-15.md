---
title: "Videos: GET /v1/videos/{video_id}/content"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#videos
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Videos: GET /v1/videos/{video_id}/content."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-videos.md
  - by-subject/bifrost-api/general/bifrost-api-videos-14.md
  - by-subject/bifrost-api/general/bifrost-api-videos-16.md
---

# Videos

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#videos · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Videos: GET /v1/videos/{video_id}/content.

## GET /v1/videos/{video_id}/content

Download video content

Downloads the binary content of a generated video.
The video must have a status of "completed" to be downloadable.
Returns the raw video file (typically MP4 format).

Operation ID: videoDownload. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /v1/videos/{video_id}/content: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| video_id | path | yes | string | Video ID in format id:provider (e.g., video_abc123:openai) |
| variant | query | no | string | Variant of the video content to download (provider-specific) One of: video, thumbnail, spritesheet |

### GET /v1/videos/{video_id}/content: responses

Response 200: Successful response. Returns the video file as binary content.

Content type: video/mp4, application/octet-stream. Schema: string (binary)

Response 400: Bad request. Schema: BifrostError

Response 404: Video not found or not yet available. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /v1/videos/{video_id}/remix

Remix a video

Creates a new video generation job by remixing an existing video with a new prompt.
The source video must have a status of "completed" to be remixed.
Returns a new video generation job that can be polled for completion.

Operation ID: videoRemix. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/videos/{video_id}/remix: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| video_id | path | yes | string | Video ID in format id:provider (e.g., video_abc123:openai) |

## POST /v1/videos/{video_id}/remix: request body

Required: yes.

Content type: application/json. Schema: object

- prompt: string, required. Text prompt describing how to remix the video

## POST /v1/videos/{video_id}/remix: responses

Response 200: Successful response. Returns a new video generation job object. Poll the retrieve endpoint to check completion status.

Content type: application/json. Schema: object

## POST /v1/videos/{video_id}/remix: responses (cont. 1)

- id: string. Provider-native job ID. To use in path parameters (retrieve/delete/download), combine as {id}:{provider} (e.g., task_abc123:runway)
- object: string. Object type, always "video". One of: video
- model: string. Model used for video generation
- status: string. Current lifecycle status of the video generation job: - queued: Job is waiting to be processed - in_progress: Video is currently being generated - completed: Video generation completed successfully - failed: Video generation failed. One of: queued, in_progress, completed, failed
- progress: number (float). Approximate completion percentage (0-100)
- prompt: string. Prompt used to generate the video
- remixed_from_video_id: string. Source video ID if this is a remix
- seconds: string. Duration of the generated video in seconds as a string (e.g., "4")
- size: string. Resolution of the generated video (e.g., "1920x1080")
- created_at: integer (int64). Unix timestamp (seconds) when the job was created
- completed_at: integer (int64). Unix timestamp (seconds) when the job completed
- expires_at: integer (int64). Unix timestamp (seconds) when downloadable assets expire
- videos: array of object. Generated video outputs (only present when status is "completed")
  - type: string. Output format of this video. One of: url, base64
  - url: string (uri). URL to the generated video (present when type is "url")
  - base64: string. Base64-encoded video content (present when type is "base64")
  - content_type: string. MIME type of the video (e.g., "video/mp4")
- error: object
  - code: string. Error code
  - message: string. Human-readable error message
- content_filter: object. Information about content that was filtered due to safety policies
  - filtered_count: integer. Number of items filtered
  - reasons: array of string. Human-readable reasons for filtering
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - request_type: string. Type of request that was made
