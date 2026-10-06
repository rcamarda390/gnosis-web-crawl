---
title: "Google Gemini: Imagen Format (Imagen Models)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/gemini.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Google Gemini: Imagen Format (Imagen Models)."
relates_to: ["bifrost-providers-supported-providers-gemini", "bifrost-providers-supported-providers-gemini-7", "bifrost-providers-supported-providers-gemini-9"]
---

# Google Gemini

> Source: https://docs.getbifrost.ai/providers/supported-providers/gemini.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Google Gemini: Imagen Format (Imagen Models).

## Imagen Format (Imagen Models)

* **Reference Images**: Each image in `bifrostReq.Input.Images` is converted to `ReferenceImage` with:
  * `ReferenceType`: `"REFERENCE_TYPE_RAW"`
  * `ReferenceID`: Sequential IDs starting from 1
  * `ReferenceImage.BytesBase64Encoded`: Base64-encoded image data
* **Mask Configuration**: If `Params.Mask` is provided or `maskMode` is specified:
  * Default `maskMode`: `"MASK_MODE_USER_PROVIDED"` when mask data is present
  * `maskMode` can be overridden via `ExtraParams["maskMode"]`
  * `dilation` extracted from `ExtraParams["dilation"]` (validated to range \[0, 1])
  * `maskClasses` extracted from `ExtraParams["maskClasses"]` (for `MASK_MODE_SEMANTIC`)
  * Mask image (if provided) is base64-encoded and added as `ReferenceType: "REFERENCE_TYPE_MASK"`
* **Edit Mode Mapping**: `Params.Type` is mapped to `EditMode`:
  * `"inpainting"` → `"EDIT_MODE_INPAINT_INSERTION"`
  * `"outpainting"` → `"EDIT_MODE_OUTPAINT"`
  * `"inpaint_removal"` → `"EDIT_MODE_INPAINT_REMOVAL"`
  * `"bgswap"` → `"EDIT_MODE_BGSWAP"`
  * If `Type` is not set, `editMode` can be specified directly via `ExtraParams["editMode"]`
* **Parameters**:
  * `n` → `Parameters.SampleCount`
  * `output_format` → `Parameters.OutputOptions.MimeType` (converted: `"png"` → `"image/png"`, etc.)
  * `output_compression` → `Parameters.OutputOptions.CompressionQuality`
  * `seed` (via `ExtraParams["seed"]`) → `Parameters.Seed`
  * `negativePrompt` (via `ExtraParams["negativePrompt"]`) → `Parameters.NegativePrompt`
  * `guidanceScale` (via `ExtraParams["guidanceScale"]`) → `Parameters.GuidanceScale`
  * `baseSteps` (via `ExtraParams["baseSteps"]`) → `Parameters.BaseSteps`
  * Additional Imagen-specific parameters: `addWatermark`, `includeRaiReason`, `includeSafetyAttributes`, `personGeneration`, `safetySetting`, `language`, `storageUri`

**Response Conversion**

## Imagen Format (Imagen Models) (cont. 1)

* **Standard Gemini Format**: Uses the same response conversion as image generation (see Image Generation section)
* **Imagen Format**: Uses the same response conversion as Imagen image generation (see Image Generation section)

**Endpoint Selection**

The provider automatically selects the endpoint based on model name:

* **Imagen models** (detected via `schemas.IsImagenModel()`): Uses `/v1beta/models/{model}:predict` endpoint
* **Other models**: Uses `/v1beta/models/{model}:generateContent` endpoint with image response modality

**Streaming**

Image edit streaming is not supported by Gemini.

**Image Variation**

Image variation is not supported by Gemini.

***

## 10. List Models

**Request**: GET `/v1beta/models?pageSize={limit}&pageToken={token}` (no body)

**Field mapping**:

* `name` (remove "models/" prefix) → `id` (add "gemini/" prefix)
* `displayName` → `name`
* `description` → `description`
* `inputTokenLimit` → `max_input_tokens`
* `outputTokenLimit` → `max_output_tokens`
* Context length = `inputTokenLimit + outputTokenLimit`

**Pagination**: Token-based with `nextPageToken`

***
