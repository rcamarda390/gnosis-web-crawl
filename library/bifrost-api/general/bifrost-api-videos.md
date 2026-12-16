---
title: "Videos"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#videos
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Videos."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-videos-2.md
---

# Videos

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#videos · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Videos.

Video generation and management

Operations: 7.

## GET /v1/videos

List video generation jobs

Lists video generation jobs for a specific provider. Results are paginated
and can be filtered using query parameters.

Operation ID: videoList. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## GET /v1/videos: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| provider | query | yes | string | Provider name (e.g., "openai", "gemini") |
| after | query | no | string | Cursor for pagination - ID of the last item from the previous page |
| limit | query | no | integer | Maximum number of results to return Default: 20 |
| order | query | no | string | Sort order by creation time One of: asc, desc Default: "desc" |

## GET /v1/videos: responses

Response 200: Successful response. Returns a paginated list of video generation jobs.

Content type: application/json. Schema: object

## GET /v1/videos: responses (cont. 1)

- object: string. Object type, always "list". One of: list
- data: array of object. Array of video generation jobs
  - id: string. Provider-native video ID. To use in path parameters (retrieve/delete/download), combine as {id}:{provider} (e.g., task_abc123:runway)
  - object: string. Object type, always "video". One of: video
  - model: string. Model used for generation
  - status: string. Current lifecycle status of the video generation job: - queued: Job is waiting to be processed - in_progress: Video is currently being generated - completed: Video generation completed successfully - failed: Video generation failed. One of: queued, in_progress, completed, failed
  - progress: number (float). Approximate completion percentage (0-100)
  - prompt: string. Prompt used to generate the video
  - remixed_from_video_id: string. Source video ID if this is a remix
  - seconds: string. Duration of the video in seconds as a string (e.g., "4")
  - size: string. Resolution of the generated video (e.g., "1920x1080")
  - created_at: integer (int64). Unix timestamp (seconds) when the job was created
  - completed_at: integer (int64). Unix timestamp (seconds) when the job completed
  - expires_at: integer (int64). Unix timestamp (seconds) when downloadable assets expire
  - error: object
    - code: string. Error code
    - message: string. Human-readable error message
- first_id: string. ID of the first item in the list
- last_id: string. ID of the last item in the list
- has_more: boolean. Whether there are more results available
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - request_type: string. Type of request that was made
  - pricing_request_type: string. Request type used for pricing, when it differs from request_type
  - routing_info: RoutingInfo. Which provider, model and key handled the attempt that produced this response or error, and what the caller asked for. Also sent as x-bifrost-routing-info-* response headers.
