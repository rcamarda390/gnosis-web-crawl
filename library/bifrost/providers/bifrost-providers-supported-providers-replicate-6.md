---
title: "Replicate: 7. List Models"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/replicate.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Replicate: 7. List Models."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-replicate.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-replicate-5.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-replicate-7.md
---

# Replicate

> Source: https://docs.getbifrost.ai/providers/supported-providers/replicate.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Replicate: 7. List Models.

## 7. List Models

Endpoint: /v1/models

> [!WARNING]
>
> List Models returns account-specific deployments only, not all public models on Replicate.

Deployments are private or organization models with dedicated infrastructure. The response includes:

```json theme={null}
{
  "data": [
    {
      "id": "replicate/my-org/my-deployment",
      "name": "my-deployment",
      "owner": "my-org"
    }
  ],
  "has_more": false
}
```

Usage:

1. List your deployments via this endpoint
2. Use deployment name as model identifier: replicate/my-org/my-deployment
3. Predictions route to deployment-specific endpoint: /v1/deployments/my-org/my-deployment/predictions

## Extra Parameters

## Model-Specific Parameters

The most important feature for Replicate integration is extra\_params. Parameters not in Bifrost's standard schema are flattened directly into the prediction input object.

### How It Works

```json theme={null}
// Request with extra params
{
  "model": "replicate/stability-ai/sdxl",
  "prompt": "A photo of an astronaut",
  "temperature": 0.7,          // Standard param
  "guidance_scale": 7.5,       // Model-specific (extra param)
  "num_inference_steps": 50,   // Model-specific (extra param)
  "scheduler": "DPMSolverMultistep"  // Model-specific (extra param)
}

// Converted to Replicate prediction input
{
  "version": "...",
  "input": {
    "prompt": "A photo of an astronaut",
    "temperature": 0.7,
    "guidance_scale": 7.5,       // Flattened from extra_params
    "num_inference_steps": 50,   // Flattened from extra_params
    "scheduler": "DPMSolverMultistep"  // Flattened from extra_params
  }
}
```

### Discovering Model Parameters

Each Replicate model has unique parameters. To find available parameters:

1. Model Page: Visit the model on [replicate.com](https://replicate.com)
2. OpenAPI Schema: Available at /v1/models/{owner}/{name}/versions/{version_id} (includes openapi_schema)
3. Cog Definition: Check the model's source code (if public)

## Caveats

> [accordion] System Prompt Field Support
>
> Severity: Medium
> Behavior: Not all models support system_prompt field. For unsupported models, system prompt is prepended to conversation prompt.
> Impact: Prompt structure differs between models
> Models Affected: meta/meta-llama-3-8b, meta/llama-2-70b, openai/gpt-oss-20b, openai/o1-mini, xai/grok-4, and all deepseek-ai/deepseek* models

> [accordion] Input Image Field Mapping
>
> Severity: Medium
> Behavior: Different models expect input images in different fields (image_prompt, input_image, image, input_images)
> Impact: Bifrost automatically maps to correct field based on model
> Models Affected: Flux family models (see Input Image Field Mapping table)

> [accordion] Image Content in Chat
>
> Severity: Low
> Behavior: Only non-base64 image URLs from message content blocks are extracted to image_input
> Impact: Base64-encoded images in messages are ignored

> [accordion] Model-Specific Parameters
>
> Severity: Medium
> Behavior: Each model has unique input schema; standard parameters may not work for all models
> Impact: Requires checking model documentation for available parameters
> Mitigation: Use extra_params for model-specific fields
