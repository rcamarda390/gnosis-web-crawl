---
title: "Videos: POST /v1/videos: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#videos
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Videos: POST /v1/videos: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-videos.md
  - by-subject/bifrost-api/general/bifrost-api-videos-3.md
  - by-subject/bifrost-api/general/bifrost-api-videos-5.md
---

# Videos

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#videos · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Videos: POST /v1/videos: request body.

## POST /v1/videos: request body

Required: yes.

Content type: application/json. Schema: object

- model: string, required. Model identifier in format provider/model
- prompt: string. Text prompt describing the video to generate. Optional for operations driven purely by an input asset, such as image-to-3D.
- type: string. Operation selector for providers that run more than one async task type on this endpoint (e.g. 3d for mesh generation on Runware). Omit for standard video generation.. One of: 3d, upscale, background_removal, remove_background, remove_bg
- output_format: string. Output container format. One of: mp4, webm, mov
- input_reference: string. Optional reference image for image-to-video. OpenAI and Gemini require a base64 data URL (e.g., data:image/png;base64,...). Runway and Replicate accept both data URLs and plain URLs.
- seconds: string. Duration of the video in seconds as a string (e.g., "4")
- size: string. Resolution of the generated video (e.g., 1280x720, 720x1280, 1920x1080)
- negative_prompt: string. Text describing what to avoid in the generated video
- seed: integer. Seed for reproducible generation
- video_uri: string. Source video URI for video-to-video generation (provider-specific, e.g. GCS URI)
- audio: boolean. Enable audio generation in the video (supported by select providers/models)
- fallbacks: array of Fallback. Fallback models to try if primary model fails
  - provider: ModelProvider, required. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
  - model: string, required. Model name

## POST /v1/videos: responses

Response 200: Successful response. Returns a video generation job object with status information. Poll the retrieve endpoint to check completion status.

Content type: application/json. Schema: object

## POST /v1/videos: responses (cont. 1)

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
