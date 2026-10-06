---
title: "Hugging Face: Example Usage"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Hugging Face: Example Usage."
relates_to: ["bifrost-providers-supported-providers-huggingface", "bifrost-providers-supported-providers-huggingface-5", "bifrost-providers-supported-providers-huggingface-7"]
---

# Hugging Face

> Source: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Hugging Face: Example Usage.

## Example Usage

<Tabs>
  <Tab title="Gateway - fal-ai">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/generations \
      -H "Content-Type: application/json" \
      -d '{
        "model": "huggingface/fal-ai/fal-ai/flux/dev",
        "prompt": "A futuristic cityscape at sunset",
        "size": "1024x1024",
        "n": 2,
        "output_format": "png",
        "response_format": "url"
      }'
    ```
  </Tab>

  <Tab title="Gateway - Streaming (fal-ai only)">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/generations \
      -H "Content-Type: application/json" \
      -d '{
        "model": "huggingface/fal-ai/fal-ai/flux/dev",
        "prompt": "A futuristic cityscape at sunset",
        "size": "1024x1024",
        "stream": true
      }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.ImageGenerationRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostImageGenerationRequest{
        Provider: schemas.HuggingFace,
        Model:    "huggingface/fal-ai/fal-ai/flux/dev",
        Input: &schemas.ImageGenerationInput{
            Prompt: "A futuristic cityscape at sunset",
        },
        Params: &schemas.ImageGenerationParameters{
            Size:         schemas.Ptr("1024x1024"),
            N:            schemas.Ptr(2),
            OutputFormat: schemas.Ptr("png"),
            ResponseFormat: schemas.Ptr("url"),
            Seed:         schemas.Ptr(42),
            NegativePrompt: schemas.Ptr("blurry, low quality"),
            NumInferenceSteps: schemas.Ptr(50),
            ExtraParams: map[string]interface{}{
                "guidance_scale": 7.5,
                "acceleration": "t4",
                "enable_prompt_expansion": true,
            },
        },
    })
    ```
  </Tab>

## Example Usage (cont. 1)

  <Tab title="Go SDK - Streaming">
    ```go theme={null}
    streamChan, err := client.ImageGenerationStreamRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostImageGenerationRequest{
        Provider: schemas.HuggingFace,
        Model:    "huggingface/fal-ai/fal-ai/flux/dev",
        Input: &schemas.ImageGenerationInput{
            Prompt: "A futuristic cityscape at sunset",
        },
        Params: &schemas.ImageGenerationParameters{
            Size:    schemas.Ptr("1024x1024"),
            N:       schemas.Ptr(2),
        },
    })

    for stream := range streamChan {
        if stream.BifrostImageGenerationStreamResponse != nil {
            chunk := stream.BifrostImageGenerationStreamResponse
            if chunk.URL != "" {
                // Handle image URL
            } else if chunk.B64JSON != "" {
                // Handle base64 image data
            }
        }
    }
    ```
  </Tab>
</Tabs>

## Provider-Specific Notes

* **fal-ai**:
  * When `response_format="b64_json"`, `sync_mode` is automatically set to `true`
  * When `moderation="low"`, `enable_safety_checker` is set to `false`
  * `output_format: "jpg"` is normalized to `"jpeg"`
* **nebius**:
  * `response_extension: "jpeg"` is normalized to `"jpg"` (Nebius inconsistency)
  * LoRAs can be provided as `{"url": scale}` map or `[{"url": "...", "scale": ...}]` array
* **hf-inference**:
  * Minimal format, only prompt supported
  * Returns raw image bytes (automatically base64-encoded)
* **together**:
  * OpenAI-compatible format
  * `response_format: "b64_json"` is converted to `"base64"`
