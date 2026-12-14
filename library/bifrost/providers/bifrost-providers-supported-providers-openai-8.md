---
title: "OpenAI: 7. Image Generation"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/openai.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenAI: 7. Image Generation."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai-7.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai-9.md
---

# OpenAI

> Source: https://docs.getbifrost.ai/providers/supported-providers/openai.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenAI: 7. Image Generation.

## 7. Image Generation

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| model | string | ✅ | Model identifier (e.g., dall-e-3) |
| prompt | string | ✅ | Text description of the image to generate |
| n | int | ❌ | Number of images to generate (1-10) |
| size | string | ❌ | Image size: "256x256", "512x512", "1024x1024", "1792x1024", "1024x1792", "1536x1024", "1024x1536", "auto" |
| quality | string | ❌ | Image quality: "auto", "high", "medium", "low", "hd", "standard" |
| style | string | ❌ | Image style: "natural", "vivid" |
| response_format | string | ❌ | Response format: "url" or "b64_json" |
| background | string | ❌ | Background: "transparent", "opaque", "auto" |
| output_format | string | ❌ | Output format: "png", "webp", "jpeg" |
| output_compression | int | ❌ | Compression level (0-100%) |
| partial_images | int | ❌ | Number of partial images (0-3) |
| moderation | string | ❌ | Moderation level: "low", "auto" |
| user | string | ❌ | User identifier |

Request Conversion

OpenAI is the baseline schema for image generation. Parameters are passed through with minimal conversion:

* Model & Prompt: bifrostReq.Model → req.Model, bifrostReq.Prompt → req.Prompt
* Parameters: All fields from bifrostReq (ImageGenerationParameters) are embedded directly into the OpenAI request struct via struct embedding. No field mapping or transformation is performed.
* Streaming: When streaming is requested, stream: true is set in the request body.

Response Conversion

* Non-streaming: OpenAI responses are unmarshaled directly into BifrostImageGenerationResponse since Bifrost's response schema is a superset of OpenAI's format. All fields are passed through as-is.
* Streaming: OpenAI streaming responses use Server-Sent Events (SSE) format with event types:

  * image_generation.partial_image: Intermediate image chunks with b64_json data
  * image_generation.completed: Final chunk for each image with usage information
  * error: Error events

  Each chunk includes:

## 7. Image Generation (cont. 1)

  * type: Event type
  * sequence_number: Sequence number of the chunk
  * partial_image_index: Image index (0-N) for partial images
  * b64_json: Base64-encoded image data (pointer, may be nil)
  * usage: Token usage (only in completed events)
  * created_at, size, quality, background, output_format: Additional metadata

  Bifrost converts these to BifrostImageGenerationStreamResponse chunks with:

  * Per-image chunkIndex tracking for proper ordering within each image
  * Index field indicating which image (0-N) the chunk belongs to
  * PartialImageIndex set only for partial images (not completed events)
  * Usage information attached to completed chunks
  * Latency tracking per chunk

Endpoint: /v1/images/generations

## 8. Image Edit

> [!WARNING]
>
> Requests use multipart/form-data, not JSON.

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| model | string | ✅ | Model identifier |
| prompt | string | ✅ | Text description of the edit |
| image[] | binary | ✅ | Image file(s) to edit (multipart form-data, supports multiple images) |
| mask | binary | ❌ | Mask image file (multipart form-data) |
| n | int | ❌ | Number of images to generate (1-10) |
| size | string | ❌ | Image size: "256x256", "512x512", "1024x1024", "1536x1024", "1024x1536", "auto" |
| quality | string | ❌ | Image quality: "auto", "high", "medium", "low", "standard" |
| response_format | string | ❌ | Response format: "url" or "b64_json" |
| background | string | ❌ | Background: "transparent", "opaque", "auto" |
| input_fidelity | string | ❌ | Input fidelity: "low", "high" |
| partial_images | int | ❌ | Number of partial images (0-3) |
| output_format | string | ❌ | Output format: "png", "webp", "jpeg" |
| output_compression | int | ❌ | Compression level (0-100%) |
| user | string | ❌ | User identifier |
| stream | bool | ❌ | Enable streaming response |

Request Conversion
