---
title: "Videos: POST /v1/videos/edits: request body (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#videos
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Videos: POST /v1/videos/edits: request body (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-videos.md
  - by-subject/bifrost-api/general/bifrost-api-videos-6.md
  - by-subject/bifrost-api/general/bifrost-api-videos-8.md
---

# Videos

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#videos · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Videos: POST /v1/videos/edits: request body (cont. 1).

## POST /v1/videos/edits: request body (cont. 1)

- model: string, required. Model identifier in format provider/model
- video: object, required. Source video for an edit. Supply exactly one of id or url. Output geometry and duration are derived from the source and are not accepted as parameters.
  - id: string. Provider-side video ID, as returned by a previous generation
  - url: string. Public URL or data URI
- prompt: string. Text prompt describing the edit. Required except for operation types driven purely by the source video: background_removal and upscale.
- type: string. Operation selector. Omit for prompt-driven editing. Support varies by provider; unsupported values fall back to a standard edit.. One of: upscale, background_removal, remove_background, remove_bg
- seed: integer. Seed for reproducible editing
- output_format: string. Output container format. One of: mp4, webm, mov
- upscale_factor: integer. Multiply each dimension by this factor. type: "upscale" only; mutually exclusive with target_megapixels.
- target_megapixels: integer. Target output size in megapixels. type: "upscale" only; mutually exclusive with upscale_factor.
- fallbacks: array of Fallback. Fallback models to try if primary model fails
  - provider: ModelProvider, required. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
  - model: string, required. Model name
Content type: multipart/form-data. Schema: object
Multipart encoding of a video edit, and the only encoding that can upload a source file. This is what the official OpenAI SDKs send unconditionally, flattening the reference form to a video[id] field. Supply exactly one of video, video[id] or video[url].

## POST /v1/videos/edits: request body (cont. 2)

- model: string, required. Model identifier in format provider/model
- video: string (binary). Source video file to upload
- video[id]: string. Provider-side video ID, as an alternative to uploading a file
- video[url]: string. Public URL of the source video, as an alternative to uploading a file
- prompt: string. Text prompt describing the edit. Required except for operation types driven purely by the source video: background_removal and upscale.
- type: string. Operation selector. Omit for prompt-driven editing. One of: upscale, background_removal, remove_background, remove_bg
- seed: integer. Seed for reproducible editing
- output_format: string. Output container format. One of: mp4, webm, mov
- upscale_factor: integer. type: "upscale" only; mutually exclusive with target_megapixels
- target_megapixels: integer. type: "upscale" only; mutually exclusive with upscale_factor

## POST /v1/videos/edits: responses

Response 200: Successful response. Returns a video job object with status information. Poll the retrieve endpoint to check completion status.

Content type: application/json. Schema: object
