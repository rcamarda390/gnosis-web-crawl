---
title: "Hugging Face: Image Edit (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Hugging Face: Image Edit (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-huggingface.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-huggingface-6.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-huggingface-8.md
---

# Hugging Face

> Source: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Hugging Face: Image Edit (cont. 1).

## Image Edit (cont. 1)

* Model Validation: Only fal-ai inference provider supports image edit. Other providers return UnsupportedOperationError.
* Image Conversion: Each image in bifrostReq.Input.Images is converted to a base64 data URL:
  * Format: data:{mimeType};base64,{base64Data}
  * MIME type detection: image/jpeg, image/webp, image/png (via http.DetectContentType)
* Image Field Selection: The provider uses different image fields based on model capabilities:
  * Multi-image models (e.g., fal-ai/flux-2/edit, fal-ai/flux-2-pro/edit): Uses image_urls array field
  * Single-image models (e.g., fal-ai/flux-pro/kontext, fal-ai/flux/dev/image-to-image): Uses image_url string field
  * Override: ExtraParams["use_image_urls"] can override the automatic selection
  * Fallback: For unknown models, uses image_url if single image, image_urls if multiple images
* Parameter Mapping:
  * prompt → Prompt
  * n → NumImages
  * size → ImageSize (converted from "WxH" string to {Width, Height} object)
  * output_format → OutputFormat ("jpg" normalized to "jpeg")
  * seed (via ExtraParams["seed"]) → Seed
  * num_inference_steps (via ExtraParams["num_inference_steps"]) → NumInferenceSteps
  * guidance_scale (via ExtraParams["guidance_scale"]) → GuidanceScale
  * acceleration (via ExtraParams["acceleration"]) → Acceleration
  * enable_safety_checker (via ExtraParams["enable_safety_checker"]) → EnableSafetyChecker

Response Conversion

## Image Edit (cont. 2)

* Non-streaming: Uses the same response conversion as image generation (see Image Generation section)
* Streaming: fal-ai streaming responses use Server-Sent Events (SSE) format:
  * Event Type: Server-Sent Events with data: prefix
  * Chunk Format: Each SSE event contains JSON with images[] array (or data.images[] in API envelope format)
  * Stream Processing:
    * Each image in images[] becomes a separate stream chunk
    * Chunks have type: "image_edit.partial_image" until stream completion
    * Final chunk has type: "image_edit.completed" with the last image data
    * Images can be delivered as url (public URL) or b64_json (base64-encoded)
  * Response Structure: Handles both API envelope format (Data.Images) and legacy flattened format (Images)
  * URL Pattern: /fal-ai/{model_id}/stream (appended to base URL)

Endpoint: /fal-ai/{model_id} (non-streaming), /fal-ai/{model_id}/stream (streaming)

Image Variation

Image variation is not supported by HuggingFace.

## Raw JSON Body Handling

While most providers strictly serialize a struct to JSON, the Hugging Face provider's Transcription method demonstrates a hybrid approach depending on the inference provider:

### Embedding Requests

For embedding requests, different providers expect different field names:

* Standard providers (most): Use input field
* hf-inference: Uses inputs field (plural)

Request Structure:

```go theme={null}
type HuggingFaceEmbeddingRequest struct {
    Input    interface{} `json:"input,omitempty"`    // Used by all providers except hf-inference
    Inputs   interface{} `json:"inputs,omitempty"`   // Used by hf-inference
    Provider *string     `json:"provider,omitempty"` // Identifies the inference backend
    Model    *string     `json:"model,omitempty"`
    // ... other fields
}
```

The converter in embedding.go populates both fields to ensure compatibility across providers.

### Differences in Inference Provider Constraints

This multi-mode approach allows the provider to support diverse API contracts within a single implementation structure, accommodating:

1. Legacy endpoints that expect raw binary data
2. Modern JSON APIs with different schema expectations
3. Third-party providers (like fal-ai) with custom requirements
4. Performance optimizations (raw bytes avoid JSON overhead for hf-inference)

This flexibility allows the provider to support diverse API contracts within a single implementation structure.
