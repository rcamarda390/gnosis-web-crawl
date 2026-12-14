---
title: "AWS Bedrock: Type values for explicit task selection"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: Type values for explicit task selection."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-16.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-18.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: Type values for explicit task selection.

## Type values for explicit task selection

You can set the type field to override model-name inference. This is especially useful with deployment aliases where the alias name may not contain the Stability AI model pattern.

| type value | Stability AI task |
| - | - |
| inpainting or inpaint | inpaint |
| outpainting or outpaint | outpaint |
| background_removal or remove_background or remove_bg | remove-bg |
| erase_object | erase-object |
| upscale_fast | upscale-fast |
| upscale_creative | upscale-creative |
| upscale_conservative | upscale-conservative |
| recolor | recolor |
| search_replace | search-replace |
| control_sketch | control-sketch |
| control_structure | control-structure |
| style_guide | style-guide |
| style_transfer | style-transfer |

## Example requests

> [tab] Inpaint
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/edits \
>   -F "model=bedrock/us.stability.stable-image-inpaint-v1:0" \
>   -F "image[]=@photo.png;type=image/png" \
>   -F "mask=@mask.png;type=image/png" \
>   -F "prompt=A beautiful garden replacing the masked area" \
>   -F "negative_prompt=ugly, blurry" \
>   -F "output_format=png"
> ```

> [tab] Style transfer
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/edits \
>   -F "model=bedrock/us.stability.stable-style-transfer-v1:0" \
>   -F "image[]=@content.png;type=image/png" \
>   -F "image[]=@style.png;type=image/png" \
>   -F "prompt=Apply the artistic style to the content image" \
>   -F "style_strength=0.8" \
>   -F "composition_fidelity=0.5" \
>   -F "change_strength=0.4" \
>   -F "output_format=png"
> ```

> [tab] Outpaint
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/edits \
>   -F "model=bedrock/us.stability.stable-outpaint-v1:0" \
>   -F "image[]=@photo.png;type=image/png" \
>   -F "prompt=Extend the scene naturally" \
>   -F "left=200" \
>   -F "right=200" \
>   -F "output_format=png"
> ```

> [tab] Remove background
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/edits \
>   -F "model=bedrock/us.stability.stable-image-remove-background-v1:0" \
>   -F "image[]=@photo.png;type=image/png" \
>   -F "output_format=png"
> ```

> [tab] Erase object
>
> No prompt required. Set type=erase_object to skip gateway prompt validation.
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/edits \
>   -F "model=bedrock/us.stability.stable-image-erase-object-v1:0" \
>   -F "image[]=@photo.png;type=image/png" \
>   -F "mask=@mask.png;type=image/png" \
>   -F "type=erase_object" \
>   -F "output_format=png"
> ```

## Example requests (cont. 1)

> [tab] Fast upscale
>
> No prompt required. Set type=upscale_fast to skip gateway prompt validation.
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/edits \
>   -F "model=bedrock/us.stability.stable-fast-upscale-v1:0" \
>   -F "image[]=@photo.png;type=image/png" \
>   -F "type=upscale_fast" \
>   -F "output_format=png"
> ```

Endpoint: invoke endpoint (same as all other Bedrock image operations)

Streaming: Not supported.

## 7. Image Variation

> [!WARNING]
>
> Requests use multipart/form-data, not JSON.

Supported image variation models: Titan Image Generator v1, Titan Image Generator v2, Nova Canvas v1

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| model | string | ✅ | Model identifier (must be Titan or Nova Canvas model) |
| image | binary | ✅ | Image file to create variations from (supports multiple images via image[]) |
| n | int | ❌ | Number of images to generate (1-10) |
| size | string | ❌ | Image size: "WxH" format (e.g., "1024x1024") |
| quality | string | ❌ | Image quality. See Quality Mapping for supported values. |
| cfgScale | float | ❌ | CFG scale (via ExtraParams["cfgScale"]) |
| prompt | string | ❌ | Prompt/text for variation (via ExtraParams["prompt"]) |
| negativeText | string | ❌ | Negative prompt (via ExtraParams["negativeText"]) |
| similarityStrength | float | ❌ | Similarity strength (via ExtraParams["similarityStrength"]): Range 0.2 to 1.0 |

Request Conversion
