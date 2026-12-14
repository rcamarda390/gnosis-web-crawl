---
title: "Hugging Face: Example Usage (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Hugging Face: Example Usage (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-huggingface.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-huggingface-5.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-huggingface-7.md
---

# Hugging Face

> Source: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Hugging Face: Example Usage (cont. 1).

## Example Usage (cont. 1)

> [tab] Go SDK - Streaming
>
> ```go theme={null}
> streamChan, err := client.ImageGenerationStreamRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostImageGenerationRequest{
>     Provider: schemas.HuggingFace,
>     Model:    "huggingface/fal-ai/fal-ai/flux/dev",
>     Input: &schemas.ImageGenerationInput{
>         Prompt: "A futuristic cityscape at sunset",
>     },
>     Params: &schemas.ImageGenerationParameters{
>         Size:    schemas.Ptr("1024x1024"),
>         N:       schemas.Ptr(2),
>     },
> })
>
> for stream := range streamChan {
>     if stream.BifrostImageGenerationStreamResponse != nil {
>         chunk := stream.BifrostImageGenerationStreamResponse
>         if chunk.URL != "" {
>             // Handle image URL
>         } else if chunk.B64JSON != "" {
>             // Handle base64 image data
>         }
>     }
> }
> ```

## Provider-Specific Notes

* fal-ai:
  * When response_format="b64_json", sync_mode is automatically set to true
  * When moderation="low", enable_safety_checker is set to false
  * output_format: "jpg" is normalized to "jpeg"
* nebius:
  * response_extension: "jpeg" is normalized to "jpg" (Nebius inconsistency)
  * LoRAs can be provided as {"url": scale} map or [{"url": "...", "scale": ...}] array
* hf-inference:
  * Minimal format, only prompt supported
  * Returns raw image bytes (automatically base64-encoded)
* together:
  * OpenAI-compatible format
  * response_format: "b64_json" is converted to "base64"

## Image Edit

> [!WARNING]
>
> Requests use multipart/form-data, not JSON.

Only fal-ai supports image editing for HuggingFace. Image edit requests are routed to fal-ai inference provider.

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| model | string | ✅ | Model identifier (must be huggingface/fal-ai/{model_id}) |
| prompt | string | ✅ | Text description of the edit |
| image[] | binary | ✅ | Image file(s) to edit (supports multiple images for some models) |
| n | int | ❌ | Number of images to generate (1-10) |
| size | string | ❌ | Image size: "WxH" format (e.g., "1024x1024") |
| output_format | string | ❌ | Output format: "png", "webp", "jpeg" (note: "jpg" is normalized to "jpeg") |
| seed | int | ❌ | Seed for reproducibility (via ExtraParams["seed"]) |
| num_inference_steps | int | ❌ | Number of inference steps (via ExtraParams["num_inference_steps"]) |
| guidance_scale | float | ❌ | Guidance scale (via ExtraParams["guidance_scale"]) |
| acceleration | string | ❌ | Acceleration mode (via ExtraParams["acceleration"]) |
| enable_safety_checker | bool | ❌ | Enable safety checker (via ExtraParams["enable_safety_checker"]) |
| use_image_urls | bool | ❌ | Override image field selection (via ExtraParams["use_image_urls"]) |

Request Conversion
