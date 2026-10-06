---
title: "AWS Bedrock: 6. Image Edit (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock: 6. Image Edit (cont. 1)."
relates_to: ["bifrost-providers-supported-providers-bedrock", "bifrost-providers-supported-providers-bedrock-14", "bifrost-providers-supported-providers-bedrock-16"]
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock: 6. Image Edit (cont. 1).

## 6. Image Edit (cont. 1)

* **Task Type Mapping**: `Params.Type` is mapped to `taskType`:
  * `"inpainting"` → `"INPAINTING"`
  * `"outpainting"` → `"OUTPAINTING"`
  * `"background_removal"` → `"BACKGROUND_REMOVAL"`
  * Any other value returns an error: `"unsupported type for Bedrock"`
* **Image Conversion**: First image in `Input.Images` is converted to base64: `image.Image` → base64 string
* **Task-Specific Parameters**:
  * **INPAINTING**: Uses `inPaintingParams`:
    * `prompt` → `inPaintingParams.text`
    * `image` (base64) → `inPaintingParams.image`
    * `mask` (if present) → `inPaintingParams.maskImage` (base64)
    * `negative_text` (via `ExtraParams`) → `inPaintingParams.negativeText`
    * `mask_prompt` (via `ExtraParams`) → `inPaintingParams.maskPrompt`
    * `return_mask` (via `ExtraParams`) → `inPaintingParams.returnMask`
  * **OUTPAINTING**: Uses `outPaintingParams`:
    * `prompt` → `outPaintingParams.text`
    * `image` (base64) → `outPaintingParams.image`
    * `mask` (if present) → `outPaintingParams.maskImage` (base64)
    * `negative_text` (via `ExtraParams`) → `outPaintingParams.negativeText`
    * `mask_prompt` (via `ExtraParams`) → `outPaintingParams.maskPrompt`
    * `return_mask` (via `ExtraParams`) → `outPaintingParams.returnMask`
    * `outpainting_mode` (via `ExtraParams`, validated to `"DEFAULT"` or `"PRECISE"`) → `outPaintingParams.outPaintingMode`
  * **BACKGROUND\_REMOVAL**: Uses `backgroundRemovalParams`:
    * `image` (base64) → `backgroundRemovalParams.image`
    * No other parameters supported
* **Image Generation Config** (for INPAINTING and OUTPAINTING only):
  * `n` → `imageGenerationConfig.numberOfImages`
  * `size` → `imageGenerationConfig.width` and `imageGenerationConfig.height` (parsed from `"WxH"` format)
  * `quality` → `imageGenerationConfig.quality` (see [Quality Mapping](#quality-mapping))
  * `cfgScale` (via `ExtraParams["cfgScale"]`) → `imageGenerationConfig.cfgScale`

**Response Conversion**

## 6. Image Edit (cont. 2)

* Uses the same response structure as image generation: `BedrockImageGenerationResponse` → `BifrostImageGenerationResponse`
* Response includes:
  * `images[]`: Array of base64-encoded images
  * `maskImage`: Base64-encoded mask image (if `return_mask` was true)
  * `error`: Error message (if present)

**Endpoint**: Same as image generation: `invoke` endpoint

**Streaming**: Image edit streaming is not supported by Bedrock.

***

## Stability AI models

<Warning>Requests use **multipart/form-data**, not JSON.</Warning>

Stability AI edit models are automatically detected by their model ID (contains `"stability."`). The **task type is inferred from the model name** by default, but you can also set the `type` field explicitly - useful when using deployment aliases. See [Type values for explicit task selection](#type-values-for-explicit-task-selection) below.

## Supported models

| Model ID | Task | Images required | Prompt |
| - | - | - | - |
| `stability.stable-image-inpaint-v1:0` | inpaint | 1 + mask | ✅ |
| `stability.stable-outpaint-v1:0` | outpaint | 1 (optional mask) | ✅ |
| `stability.stable-image-search-recolor-v1:0` | recolor | 1 | ✅ |
| `stability.stable-image-search-replace-v1:0` | search-replace | 1 | ✅ |
| `stability.stable-image-erase-object-v1:0` | erase-object | 1 + mask | ❌ |
| `stability.stable-image-remove-background-v1:0` | remove-bg | 1 | ❌ |
| `stability.stable-image-control-sketch-v1:0` | control-sketch | 1 | ✅ |
| `stability.stable-image-control-structure-v1:0` | control-structure | 1 | ✅ |
| `stability.stable-image-style-guide-v1:0` | style-guide | 1 | ✅ |
| `stability.stable-style-transfer-v1:0` | style-transfer | **2 required** | ✅ |
| `stability.stable-creative-upscale-v1:0` | upscale-creative | 1 | ✅ |
| `stability.stable-conservative-upscale-v1:0` | upscale-conservative | 1 | ✅ |
| `stability.stable-fast-upscale-v1:0` | upscale-fast | 1 | ❌ |
