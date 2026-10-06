---
title: "AWS Bedrock: Common parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock: Common parameters."
relates_to: ["bifrost-providers-supported-providers-bedrock", "bifrost-providers-supported-providers-bedrock-15", "bifrost-providers-supported-providers-bedrock-17"]
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock: Common parameters.

## Common parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| `model` | string | ✅ | Stability AI model ID (see table above) |
| `image[]` | binary | ✅ | Input image(s). `style-transfer` requires exactly 2. |
| `prompt` | string | task-dependent | Required for all tasks except `remove-bg`, `upscale-fast`, and `erase-object`. For these no-prompt operations, set `type` to `remove_background`, `upscale_fast`, or `erase_object` to skip prompt validation at the gateway level. |
| `negative_prompt` | string | ❌ | Not applied for: `remove-bg`, `upscale-fast`, `erase-object` |
| `seed` | int | ❌ | Not applied for: `remove-bg`, `upscale-fast` |
| `mask` | binary | task-dependent | Required for: `inpaint`, `erase-object`; ignored for others |

## Task-specific extra parameters

Pass these via `extra_params` (Go SDK) or as top-level form fields (Gateway).

| Extra parameter | Type | Task(s) |
| - | - | - |
| `output_format` | string | All - `"png"`, `"jpeg"`, `"webp"` |
| `style_preset` | string | inpaint, outpaint, recolor, search-replace, control-sketch, control-structure, style-guide, upscale-creative |
| `grow_mask` | int | inpaint, recolor, search-replace, erase-object |
| `left`, `right`, `up`, `down` | int | outpaint - pixels to expand in each direction |
| `creativity` | float | upscale-creative, upscale-conservative, outpaint |
| `select_prompt` | string | recolor - which region to recolor |
| `search_prompt` | string | search-replace - what object to find and replace |
| `control_strength` | float | control-sketch, control-structure - 0.0–1.0 |
| `aspect_ratio` | string | style-guide - output aspect ratio |
| `fidelity` | float | style-guide - 0.0–1.0 |
| `style_strength` | float | style-transfer - 0.0–1.0 |
| `composition_fidelity` | float | style-transfer - 0.0–1.0 |
| `change_strength` | float | style-transfer - 0.0–1.0 |

<Note>
  **Style-transfer image order matters.** The first image (`image[0]`) becomes
  `init_image` (the content to transform) and the second (`image[1]`) becomes
  `style_image` (the artistic reference). Both images must be non-empty.
</Note>

## Type values for explicit task selection

You can set the `type` field to override model-name inference. This is especially useful with deployment aliases where the alias name may not contain the Stability AI model pattern.

| `type` value | Stability AI task |
| - | - |
| `inpainting` or `inpaint` | inpaint |
| `outpainting` or `outpaint` | outpaint |
| `background_removal` or `remove_background` or `remove_bg` | remove-bg |
| `erase_object` | erase-object |
| `upscale_fast` | upscale-fast |
| `upscale_creative` | upscale-creative |
| `upscale_conservative` | upscale-conservative |
| `recolor` | recolor |
| `search_replace` | search-replace |
| `control_sketch` | control-sketch |
| `control_structure` | control-structure |
| `style_guide` | style-guide |
| `style_transfer` | style-transfer |
