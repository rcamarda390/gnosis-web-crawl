---
title: "Hugging Face: Supported Inference Providers"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Hugging Face: Supported Inference Providers."
relates_to: ["bifrost-providers-supported-providers-huggingface", "bifrost-providers-supported-providers-huggingface-3", "bifrost-providers-supported-providers-huggingface-5"]
---

# Hugging Face

> Source: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Hugging Face: Supported Inference Providers.

## Supported Inference Providers

| Provider | Non-Streaming | Streaming | Notes |
| - | - | - | - |
| `hf-inference` | ✅ | ❌ | Simple prompt-only format, returns raw image bytes |
| `fal-ai` | ✅ | ✅ | Full parameter support, supports streaming via Server-Sent Events |
| `nebius` | ✅ | ❌ | Uses Nebius-specific format with width/height, LoRAs support |
| `together` | ✅ | ❌ | OpenAI-compatible format |

## Request Conversion

The provider automatically routes to the appropriate inference provider based on the model string format: `huggingface/{provider}/{model_id}`.

#### 1. `hf-inference`

The simplest format, only requires a prompt:

* **Request Structure**:
  ```go theme={null}
  type HuggingFaceHFInferenceImageGenerationRequest struct {
      Inputs string `json:"inputs"` // The prompt text
  }
  ```
* **Response**: Raw image bytes (PNG/JPEG), automatically base64-encoded in Bifrost response
* **Limitations**: No size, quality, or other parameter support

#### 2. `fal-ai`

The most feature-rich provider with extensive parameter support:

## Request Conversion (cont. 1)

* **Request Structure**:
  ```go theme={null}
  type HuggingFaceFalAIImageGenerationRequest struct {
      Prompt                string                `json:"prompt"`
      NumImages             *int                  `json:"num_images,omitempty"`        // Maps from params.n
      ResponseFormat        *string               `json:"response_format,omitempty"`   // "url" or "b64_json"
      ImageSize             *HuggingFaceFalAISize `json:"image_size,omitempty"`        // {width, height} from size
      NegativePrompt        *string               `json:"negative_prompt,omitempty"`
      GuidanceScale         *float64              `json:"guidance_scale,omitempty"`    // From extra_params
      NumInferenceSteps     *int                  `json:"num_inference_steps,omitempty"`
      Seed                  *int                  `json:"seed,omitempty"`
      OutputFormat          *string               `json:"output_format,omitempty"`    // "png", "jpeg", "webp" (jpg→jpeg)
      SyncMode              *bool                 `json:"sync_mode,omitempty"`        // Auto-set if response_format="b64_json"
      EnableSafetyChecker   *bool                 `json:"enable_safety_checker,omitempty"` // Auto-set if moderation="low"
      Acceleration          *string               `json:"acceleration,omitempty"`      // From extra_params
      EnablePromptExpansion *bool                 `json:"enable_prompt_expansion,omitempty"` // From extra_params
  }
  ```
* **Parameter Mappings**:
  * `n` → `num_images`
  * `size` (e.g., `"1024x1024"`) → `image_size: {width: 1024, height: 1024}`
  * `output_format: "jpg"` → `output_format: "jpeg"` (normalized)
  * `response_format: "b64_json"` → `sync_mode: true`
  * `moderation: "low"` → `enable_safety_checker: false`
* **Response**: JSON with `images[]` array containing `url` and/or `b64_json` fields
* **Extra Parameters**: Supports `guidance_scale`, `acceleration`, `enable_prompt_expansion`, `enable_safety_checker` via `extra_params`
