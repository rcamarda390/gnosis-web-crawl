---
title: "Runware: Examples"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/runware.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Runware: Examples."
relates_to: ["bifrost-providers-supported-providers-runware", "bifrost-providers-supported-providers-runware-2", "bifrost-providers-supported-providers-runware-4"]
---

# Runware

> Source: https://docs.getbifrost.ai/providers/supported-providers/runware.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Runware: Examples.

## Examples

<Tabs>
  <Tab title="Image-to-image">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/edits \
      --form 'model="runware/google:4@1"' \
      --form 'image_url="https://example.com/teapot.jpg"' \
      --form 'prompt="make the teapot blue"'
    ```
  </Tab>

  <Tab title="Inpainting">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/edits \
      --form 'model="runware/runware:102@1"' \
      --form 'image[]=@"image.png"' \
      --form 'mask=@"mask.png"' \
      --form 'prompt="a bunch of yellow sunflowers"'
    ```
  </Tab>

  <Tab title="Upscale">
    Per-model tuning that has no Bifrost equivalent goes in `settings`, which reaches Runware with its JSON types intact.

    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/edits \
      -H "Content-Type: application/json" \
      -d '{
        "model": "runware/topazlabs:wonder@3.5",
        "images": ["https://example.com/teapot.jpg"],
        "type": "upscale",
        "upscale_factor": 4,
        "settings": {
          "enhancementStrength": "high",
          "grain": { "size": 1.5 }
        }
      }'
    ```
  </Tab>

  <Tab title="Background removal">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/edits \
      --form 'model="runware/ideogram:remove-background@0"' \
      --form 'image_url="https://example.com/teapot.jpg"' \
      --form 'type="background_removal"'
    ```
  </Tab>

  <Tab title="Segmentation">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/edits \
      --form 'model="runware/runware:35@1"' \
      --form 'image_url="https://example.com/teapot.jpg"' \
      --form 'type="segmentation"'
    ```
  </Tab>

## Examples (cont. 1)

  <Tab title="ControlNet">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/edits \
      --form 'model="runware/runware:controlnet-preprocess@canny"' \
      --form 'image_url="https://example.com/teapot.jpg"' \
      --form 'type="controlnet_preprocess"'
    ```
  </Tab>
</Tabs>

**Response**: same shape as Image Generation (`data[].url` or `data[].b64_json`). Masking models additionally return `data[].detections[]` with the regions they located.

***

## 3. Video Generation
