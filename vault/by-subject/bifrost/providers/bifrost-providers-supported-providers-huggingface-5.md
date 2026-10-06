---
title: "Hugging Face: Request Conversion (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Hugging Face: Request Conversion (cont. 2)."
relates_to: ["bifrost-providers-supported-providers-huggingface", "bifrost-providers-supported-providers-huggingface-4", "bifrost-providers-supported-providers-huggingface-6"]
---

# Hugging Face

> Source: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Hugging Face: Request Conversion (cont. 2).

## Request Conversion (cont. 2)

#### 3. `nebius`

Uses Nebius-specific format with support for LoRAs:

* **Request Structure**: Uses `NebiusImageGenerationRequest` (see Nebius provider docs)
* **Parameter Mappings**:
  * `size` (e.g., `"1024x1024"`) → `width` and `height` integers
  * `output_format` → `response_extension` (normalized: "jpeg" → "jpg")
  * `seed`, `negative_prompt` → Passed directly
  * `extra_params.num_inference_steps` → `num_inference_steps`
  * `extra_params.guidance_scale` → `guidance_scale`
  * `extra_params.loras` → `loras[]` array (supports both map and array formats)
* **Response**: Uses Nebius response format, converted to Bifrost format

#### 4. `together`

OpenAI-compatible format:

* **Request Structure**:
  ```go theme={null}
  type HuggingFaceTogetherImageGenerationRequest struct {
      Prompt         string  `json:"prompt"`
      Model          string  `json:"model"`
      ResponseFormat *string `json:"response_format,omitempty"`
      Size           *string `json:"size,omitempty"`  // Passed directly
      N              *int    `json:"n,omitempty"`
      Steps          *int    `json:"steps,omitempty"`  // From num_inference_steps
  }
  ```
* **Parameter Mappings**:
  * `response_format: "b64_json"` → `response_format: "base64"`
  * `num_inference_steps` → `steps`
* **Response**: OpenAI-compatible format with `data[]` array

## Response Conversion

Each provider's response is converted to Bifrost's unified `BifrostImageGenerationResponse` format:

* **hf-inference**: Raw bytes → base64-encoded in `b64_json`
* **fal-ai**: `images[]` array → `ImageData[]` with `url` and/or `b64_json`
* **nebius**: Uses Nebius converter → Bifrost format
* **together**: `data[]` array → `ImageData[]` with `b64_json` and/or `url`

## Image Generation Streaming

**Only `fal-ai` supports streaming** for HuggingFace image generation. Streaming uses Server-Sent Events (SSE) format.

#### Streaming Request Format

```go theme={null}
type HuggingFaceFalAIImageStreamRequest struct {
    Prompt                string                `json:"prompt"`
    ResponseFormat        *string               `json:"response_format,omitempty"`
    NumImages             *int                  `json:"num_images,omitempty"`
    ImageSize             *HuggingFaceFalAISize `json:"image_size,omitempty"`
    // ... same parameters as non-streaming
}
```

#### Streaming Response Format

* **Event Type**: Server-Sent Events with `data:` prefix
* **Chunk Format**: Each SSE event contains JSON with `images[]` array
* **Stream Processing**:
  * Each image in `images[]` becomes a separate stream chunk
  * Chunks have `type: "partial"` until stream completion
  * Final chunk has `type: "completed"` with the last image data
  * Images can be delivered as `url` (public URL) or `b64_json` (base64-encoded)
* **URL Pattern**: `/fal-ai/{model_id}/stream` (appended to base URL)

#### Streaming Behavior

* **Chunk Indexing**: Each chunk has an `Index` field (0, 1, 2, ...) and `ChunkIndex` for ordering
* **Completion**: Final chunk includes all image data from the last SSE event
* **Error Handling**: Errors in SSE format are parsed and sent as `BifrostError` chunks
