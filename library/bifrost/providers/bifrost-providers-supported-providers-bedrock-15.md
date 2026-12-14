---
title: "AWS Bedrock: 6. Image Edit"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: 6. Image Edit."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-14.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-16.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: 6. Image Edit.

## 6. Image Edit

> [!WARNING]
>
> Requests use multipart/form-data, not JSON.

Supported image edit models: Titan Image Generator v1, Titan Image Generator v2, Nova Canvas v1

Bedrock supports three image edit task types: INPAINTING, OUTPAINTING, and BACKGROUND\_REMOVAL. The type field is required and must be one of these values.

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| model | string | ✅ | Model identifier (must be Titan or Nova Canvas model) |
| type | string | ✅ | Edit type: "inpainting", "outpainting", or "background_removal" |
| prompt | string | ❌ | Text description of the edit (required for inpainting/outpainting) |
| image[] | binary | ✅ | Image file(s) to edit (only first image used) |
| mask | binary | ❌ | Mask image file (for inpainting/outpainting) |
| n | int | ❌ | Number of images to generate (1-10, for inpainting/outpainting only) |
| size | string | ❌ | Image size: "WxH" format (e.g., "1024x1024", for inpainting/outpainting only) |
| quality | string | ❌ | Image quality (for inpainting/outpainting only). See Quality Mapping for supported values. |
| cfgScale | float | ❌ | CFG scale (via ExtraParams["cfgScale"], for inpainting/outpainting only) |
| negative_text | string | ❌ | Negative prompt (via ExtraParams["negative_text"], for inpainting/outpainting only) |
| mask_prompt | string | ❌ | Mask prompt (via ExtraParams["mask_prompt"], for inpainting/outpainting only) |
| return_mask | bool | ❌ | Return mask in response (via ExtraParams["return_mask"], for inpainting/outpainting only) |
| outpainting_mode | string | ❌ | Outpainting mode (via ExtraParams["outpainting_mode"], outpainting only): "DEFAULT" or "PRECISE" |

Request Conversion

## 6. Image Edit (cont. 1)

* Task Type Mapping: Params.Type is mapped to taskType:
  * "inpainting" → "INPAINTING"
  * "outpainting" → "OUTPAINTING"
  * "background_removal" → "BACKGROUND_REMOVAL"
  * Any other value returns an error: "unsupported type for Bedrock"
* Image Conversion: First image in Input.Images is converted to base64: image.Image → base64 string
* Task-Specific Parameters:
  * INPAINTING: Uses inPaintingParams:
    * prompt → inPaintingParams.text
    * image (base64) → inPaintingParams.image
    * mask (if present) → inPaintingParams.maskImage (base64)
    * negative_text (via ExtraParams) → inPaintingParams.negativeText
    * mask_prompt (via ExtraParams) → inPaintingParams.maskPrompt
    * return_mask (via ExtraParams) → inPaintingParams.returnMask
  * OUTPAINTING: Uses outPaintingParams:
    * prompt → outPaintingParams.text
    * image (base64) → outPaintingParams.image
    * mask (if present) → outPaintingParams.maskImage (base64)
    * negative_text (via ExtraParams) → outPaintingParams.negativeText
    * mask_prompt (via ExtraParams) → outPaintingParams.maskPrompt
    * return_mask (via ExtraParams) → outPaintingParams.returnMask
    * outpainting_mode (via ExtraParams, validated to "DEFAULT" or "PRECISE") → outPaintingParams.outPaintingMode
  * BACKGROUND\_REMOVAL: Uses backgroundRemovalParams:
    * image (base64) → backgroundRemovalParams.image
    * No other parameters supported
* Image Generation Config (for INPAINTING and OUTPAINTING only):
  * n → imageGenerationConfig.numberOfImages
  * size → imageGenerationConfig.width and imageGenerationConfig.height (parsed from "WxH" format)
  * quality → imageGenerationConfig.quality (see Quality Mapping)
  * cfgScale (via ExtraParams["cfgScale"]) → imageGenerationConfig.cfgScale

Response Conversion

## 6. Image Edit (cont. 2)

* Uses the same response structure as image generation: BedrockImageGenerationResponse → BifrostImageGenerationResponse
* Response includes:
  * images[]: Array of base64-encoded images
  * maskImage: Base64-encoded mask image (if return_mask was true)
  * error: Error message (if present)

Endpoint: Same as image generation: invoke endpoint

Streaming: Image edit streaming is not supported by Bedrock.
