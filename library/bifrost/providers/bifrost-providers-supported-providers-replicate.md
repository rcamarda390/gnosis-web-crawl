---
title: "Replicate"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/replicate.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Replicate."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-replicate-2.md
---

# Replicate

> Source: https://docs.getbifrost.ai/providers/supported-providers/replicate.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Replicate.

> Replicate API conversion guide - prediction-based architecture, model-specific parameters, and async/sync modes

## Overview

Replicate is architecturally different from other providers in Bifrost. It uses a prediction-based API where every request creates a "prediction" that runs asynchronously. Each model on Replicate defines its own input schema, making it highly flexible but requiring model-specific parameter knowledge.

### Key Architectural Differences

1. Prediction-Based System: All operations create predictions via /v1/predictions or deployment endpoints
2. Model-Specific Inputs: Each model has its own parameter schema (use extra_params for model-specific fields)
3. Async/Sync Modes: Predictions can run synchronously (with Prefer: wait header) or asynchronously (with polling)
4. Flexible Output: Output can be strings, arrays, URLs, or data URIs depending on the model

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | /v1/predictions |
| Responses API | ✅ | ✅ | /v1/predictions |
| Text Completions | ✅ | ✅ | /v1/predictions |
| Image Generation | ✅ | ✅ | /v1/predictions |
| Image Edit | ✅ | ✅ | /v1/predictions |
| Video Generation | ✅ | - | /v1/predictions |
| Image Variation | ❌ | ❌ | - |
| Files | ✅ | - | /v1/files |
| List Models | ✅ | - | /v1/deployments |
| Embeddings | ❌ | ❌ | - |
| Speech (TTS) | ❌ | ❌ | - |
| Transcriptions (STT) | ❌ | ❌ | - |
| Batch | ❌ | ❌ | - |

> [!NOTE]
>
> List Models returns account-specific deployments only, not all public models on Replicate.

## Setup & Configuration

Configure Replicate as a provider.

> [tab] Web UI
>
> Replicate provider dashboard
>
> 1. Navigate to Models > Model Providers. Look for Replicate under Configured Providers. If it is missing, click on Add New Provider and select Replicate.
> 2. Click Add Key or edit an existing key.
> 3. Set a name for your key.
> 4. Paste your API key directly or use an environment variable (for example, env.REPLICATE_API_TOKEN).
> 5. Leave Use Deployments Endpoint disabled for public model/version requests, or enable it for deployment routes.
> 6. Set Allowed Models to All Models (default) or the specific model allowlist you want this key to serve.
> 7. Save the provider configuration.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "replicate": {
>       "keys": [
>         {
>           "name": "replicate-key-1",
>           "value": "env.REPLICATE_API_TOKEN",
>           "models": [
>             "*"
>           ],
>           "weight": 1.0,
>           "replicate_key_config": {
>             "use_deployments_endpoint": false
>           }
>         }
>       ]
>     }
>   }
> }
> ```

> [tab] API
>
> Refer to the API documentation for [Provider Keys Management](https://docs.getbifrost.ai/api-reference/providers/create-a-key-for-a-provider.md).

> [tab] Go SDK
>
> ```go theme={null}
> case schemas.Replicate:
> return []schemas.Key{{
>         Name:   "replicate-key-1",
>         Value:  *schemas.NewSecretVar("env.REPLICATE_API_TOKEN"),
>         Models: []string{"*"},
>         Weight: 1.0,
>         ReplicateKeyConfig: &schemas.ReplicateKeyConfig{
>             UseDeploymentsEndpoint: false,
>         },
>     }}, nil
> ```

Set replicate_key_config.use_deployments_endpoint to true when requests should target /v1/deployments/{owner}/{deployment}/predictions. Use key aliases to map a Bifrost model name to the Replicate deployment path.

## Model Identification

Replicate models can be specified in three ways:

## 1. Version ID

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "replicate/5c7d5dc6dd8bf75c1acaa8565735e7986bc5b66206b55cca93cb72c9bf15ccaa",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

## 2. Model Name

Format: owner/model-name

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "replicate/meta/llama-2-7b-chat",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```
