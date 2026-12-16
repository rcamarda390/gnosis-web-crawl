---
title: "Videos: POST /v1/videos/edits: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#videos
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Videos: POST /v1/videos/edits: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-videos.md
  - by-subject/bifrost-api/general/bifrost-api-videos-7.md
  - by-subject/bifrost-api/general/bifrost-api-videos-9.md
---

# Videos

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#videos · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Videos: POST /v1/videos/edits: responses (cont. 1).

## POST /v1/videos/edits: responses (cont. 1)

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

## POST /v1/videos/edits: responses (cont. 2)

  - pricing_request_type: string. Request type used for pricing, when it differs from request_type
  - routing_info: RoutingInfo. Which provider, model and key handled the attempt that produced this response or error, and what the caller asked for. Also sent as x-bifrost-routing-info-* response headers.
    - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - (fields of ModelProvider listed above)
    - model: string. Model sent to that provider
    - key: string. Name of the stored key used, never its ID or secret
    - resolved_key_alias: ResolvedKeyAlias. Set only when the requested model matched a model alias on the key
      - model_id: string, required. Model ID sent to the provider
      - model_name: string. Canonical model name, used for pricing and logs
      - model_family: string. Resolved model family
    - is_fallback: boolean. True when a fallback served the request or returned the error. Omitted when false.
    - primary_provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - (fields of ModelProvider listed above)
    - primary_model: string. The primary attempt's model. Set only when a fallback ran.
