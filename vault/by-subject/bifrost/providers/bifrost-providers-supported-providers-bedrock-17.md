---
title: "AWS Bedrock: Example requests"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock: Example requests."
relates_to: ["bifrost-providers-supported-providers-bedrock", "bifrost-providers-supported-providers-bedrock-16", "bifrost-providers-supported-providers-bedrock-18"]
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock: Example requests.

## Example requests

<Tabs>
  <Tab title="Inpaint">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/edits \
      -F "model=bedrock/us.stability.stable-image-inpaint-v1:0" \
      -F "image[]=@photo.png;type=image/png" \
      -F "mask=@mask.png;type=image/png" \
      -F "prompt=A beautiful garden replacing the masked area" \
      -F "negative_prompt=ugly, blurry" \
      -F "output_format=png"
    ```
  </Tab>

  <Tab title="Style transfer">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/edits \
      -F "model=bedrock/us.stability.stable-style-transfer-v1:0" \
      -F "image[]=@content.png;type=image/png" \
      -F "image[]=@style.png;type=image/png" \
      -F "prompt=Apply the artistic style to the content image" \
      -F "style_strength=0.8" \
      -F "composition_fidelity=0.5" \
      -F "change_strength=0.4" \
      -F "output_format=png"
    ```
  </Tab>

  <Tab title="Outpaint">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/edits \
      -F "model=bedrock/us.stability.stable-outpaint-v1:0" \
      -F "image[]=@photo.png;type=image/png" \
      -F "prompt=Extend the scene naturally" \
      -F "left=200" \
      -F "right=200" \
      -F "output_format=png"
    ```
  </Tab>

  <Tab title="Remove background">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/edits \
      -F "model=bedrock/us.stability.stable-image-remove-background-v1:0" \
      -F "image[]=@photo.png;type=image/png" \
      -F "output_format=png"
    ```
  </Tab>

  <Tab title="Erase object">
    No prompt required. Set `type=erase_object` to skip gateway prompt validation.

    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/edits \
      -F "model=bedrock/us.stability.stable-image-erase-object-v1:0" \
      -F "image[]=@photo.png;type=image/png" \
      -F "mask=@mask.png;type=image/png" \
      -F "type=erase_object" \
      -F "output_format=png"
    ```
  </Tab>

## Example requests (cont. 1)

  <Tab title="Fast upscale">
    No prompt required. Set `type=upscale_fast` to skip gateway prompt validation.

    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/edits \
      -F "model=bedrock/us.stability.stable-fast-upscale-v1:0" \
      -F "image[]=@photo.png;type=image/png" \
      -F "type=upscale_fast" \
      -F "output_format=png"
    ```
  </Tab>
</Tabs>

**Endpoint**: `invoke` endpoint (same as all other Bedrock image operations)

**Streaming**: Not supported.

***

## 7. Image Variation

<Warning>Requests use **multipart/form-data**, not JSON.</Warning>

Supported image variation models: **Titan Image Generator v1**, **Titan Image Generator v2**, **Nova Canvas v1**

**Request Parameters**

| Parameter | Type | Required | Notes |
| - | - | - | - |
| `model` | string | ✅ | Model identifier (must be Titan or Nova Canvas model) |
| `image` | binary | ✅ | Image file to create variations from (supports multiple images via `image[]`) |
| `n` | int | ❌ | Number of images to generate (1-10) |
| `size` | string | ❌ | Image size: `"WxH"` format (e.g., `"1024x1024"`) |
| `quality` | string | ❌ | Image quality. See [Quality Mapping](#quality-mapping) for supported values. |
| `cfgScale` | float | ❌ | CFG scale (via `ExtraParams["cfgScale"]`) |
| `prompt` | string | ❌ | Prompt/text for variation (via `ExtraParams["prompt"]`) |
| `negativeText` | string | ❌ | Negative prompt (via `ExtraParams["negativeText"]`) |
| `similarityStrength` | float | ❌ | Similarity strength (via `ExtraParams["similarityStrength"]`): Range 0.2 to 1.0 |

***

**Request Conversion**
