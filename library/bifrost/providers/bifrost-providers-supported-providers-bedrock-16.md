---
title: "AWS Bedrock: Stability AI models"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: Stability AI models."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-15.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-17.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: Stability AI models.

## Stability AI models

> [!WARNING]
>
> Requests use multipart/form-data, not JSON.

Stability AI edit models are automatically detected by their model ID (contains "stability."). The task type is inferred from the model name by default, but you can also set the type field explicitly - useful when using deployment aliases. See Type values for explicit task selection below.

## Supported models

| Model ID | Task | Images required | Prompt |
| - | - | - | - |
| stability.stable-image-inpaint-v1:0 | inpaint | 1 + mask | ✅ |
| stability.stable-outpaint-v1:0 | outpaint | 1 (optional mask) | ✅ |
| stability.stable-image-search-recolor-v1:0 | recolor | 1 | ✅ |
| stability.stable-image-search-replace-v1:0 | search-replace | 1 | ✅ |
| stability.stable-image-erase-object-v1:0 | erase-object | 1 + mask | ❌ |
| stability.stable-image-remove-background-v1:0 | remove-bg | 1 | ❌ |
| stability.stable-image-control-sketch-v1:0 | control-sketch | 1 | ✅ |
| stability.stable-image-control-structure-v1:0 | control-structure | 1 | ✅ |
| stability.stable-image-style-guide-v1:0 | style-guide | 1 | ✅ |
| stability.stable-style-transfer-v1:0 | style-transfer | 2 required | ✅ |
| stability.stable-creative-upscale-v1:0 | upscale-creative | 1 | ✅ |
| stability.stable-conservative-upscale-v1:0 | upscale-conservative | 1 | ✅ |
| stability.stable-fast-upscale-v1:0 | upscale-fast | 1 | ❌ |

## Common parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| model | string | ✅ | Stability AI model ID (see table above) |
| image[] | binary | ✅ | Input image(s). style-transfer requires exactly 2. |
| prompt | string | task-dependent | Required for all tasks except remove-bg, upscale-fast, and erase-object. For these no-prompt operations, set type to remove_background, upscale_fast, or erase_object to skip prompt validation at the gateway level. |
| negative_prompt | string | ❌ | Not applied for: remove-bg, upscale-fast, erase-object |
| seed | int | ❌ | Not applied for: remove-bg, upscale-fast |
| mask | binary | task-dependent | Required for: inpaint, erase-object; ignored for others |

## Task-specific extra parameters

Pass these via extra_params (Go SDK) or as top-level form fields (Gateway).

| Extra parameter | Type | Task(s) |
| - | - | - |
| output_format | string | All - "png", "jpeg", "webp" |
| style_preset | string | inpaint, outpaint, recolor, search-replace, control-sketch, control-structure, style-guide, upscale-creative |
| grow_mask | int | inpaint, recolor, search-replace, erase-object |
| left, right, up, down | int | outpaint - pixels to expand in each direction |
| creativity | float | upscale-creative, upscale-conservative, outpaint |
| select_prompt | string | recolor - which region to recolor |
| search_prompt | string | search-replace - what object to find and replace |
| control_strength | float | control-sketch, control-structure - 0.0–1.0 |
| aspect_ratio | string | style-guide - output aspect ratio |
| fidelity | float | style-guide - 0.0–1.0 |
| style_strength | float | style-transfer - 0.0–1.0 |
| composition_fidelity | float | style-transfer - 0.0–1.0 |
| change_strength | float | style-transfer - 0.0–1.0 |

> [!NOTE]
>
> Style-transfer image order matters. The first image (image[0]) becomes
> init_image (the content to transform) and the second (image[1]) becomes
> style_image (the artistic reference). Both images must be non-empty.
