---
title: "Videos: POST /v1/videos/edits: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#videos
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Videos: POST /v1/videos/edits: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-videos.md
  - by-subject/bifrost-api/general/bifrost-api-videos-9.md
  - by-subject/bifrost-api/general/bifrost-api-videos-11.md
---

# Videos

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#videos · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Videos: POST /v1/videos/edits: responses (cont. 5).

## POST /v1/videos/edits: responses (cont. 5)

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

## GET /v1/videos/{video_id}

Retrieve a video generation job

Retrieves the status and metadata for a video generation job.
Use this endpoint to poll for completion status after creating a video generation job.
When the status is "completed", the response will include a URL to download the video.

Operation ID: videoRetrieve. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## GET /v1/videos/{video_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| video_id | path | yes | string | Video ID in format id:provider (e.g., video_abc123:openai) |

## GET /v1/videos/{video_id}: responses

Response 200: Successful response. Returns the video generation job details.

Content type: application/json. Schema: object

## GET /v1/videos/{video_id}: responses (cont. 1)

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
