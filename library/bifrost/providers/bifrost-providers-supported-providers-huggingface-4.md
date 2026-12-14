---
title: "Hugging Face: Request Conversion"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Hugging Face: Request Conversion."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-huggingface.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-huggingface-3.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-huggingface-5.md
---

# Hugging Face

> Source: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Hugging Face: Request Conversion.

## Request Conversion

The provider automatically routes to the appropriate inference provider based on the model string format: huggingface/{provider}/{model_id}.

#### 1. hf-inference

The simplest format, only requires a prompt:

* Request Structure:
  ```go theme={null}
  type HuggingFaceHFInferenceImageGenerationRequest struct {
      Inputs string `json:"inputs"` // The prompt text
  }
  ```
* Response: Raw image bytes (PNG/JPEG), automatically base64-encoded in Bifrost response
* Limitations: No size, quality, or other parameter support

#### 2. fal-ai

The most feature-rich provider with extensive parameter support:

## Request Conversion (cont. 1)

* Request Structure:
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
* Parameter Mappings:
  * n → num_images
  * size (e.g., "1024x1024") → image_size: {width: 1024, height: 1024}
  * output_format: "jpg" → output_format: "jpeg" (normalized)
  * response_format: "b64_json" → sync_mode: true
  * moderation: "low" → enable_safety_checker: false
* Response: JSON with images[] array containing url and/or b64_json fields
* Extra Parameters: Supports guidance_scale, acceleration, enable_prompt_expansion, enable_safety_checker via extra_params

#### 3. nebius

## Request Conversion (cont. 2)

Uses Nebius-specific format with support for LoRAs:

* Request Structure: Uses NebiusImageGenerationRequest (see Nebius provider docs)
* Parameter Mappings:
  * size (e.g., "1024x1024") → width and height integers
  * output_format → response_extension (normalized: "jpeg" → "jpg")
  * seed, negative_prompt → Passed directly
  * extra_params.num_inference_steps → num_inference_steps
  * extra_params.guidance_scale → guidance_scale
  * extra_params.loras → loras[] array (supports both map and array formats)
* Response: Uses Nebius response format, converted to Bifrost format

#### 4. together

OpenAI-compatible format:

* Request Structure:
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
* Parameter Mappings:
  * response_format: "b64_json" → response_format: "base64"
  * num_inference_steps → steps
* Response: OpenAI-compatible format with data[] array
