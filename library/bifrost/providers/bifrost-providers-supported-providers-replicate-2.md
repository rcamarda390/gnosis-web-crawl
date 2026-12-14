---
title: "Replicate: 3. Deployment"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/replicate.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Replicate: 3. Deployment."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-replicate.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-replicate-3.md
---

# Replicate

> Source: https://docs.getbifrost.ai/providers/supported-providers/replicate.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Replicate: 3. Deployment.

## 3. Deployment

Configure deployed models in the Replicate key configuration. Deployments map custom model identifiers to actual deployment paths.

Configuration Example:

```json theme={null}
{
  "provider": "replicate",
  "keys": [
    {
      "name": "replicate-deployments",
      "value": "env.REPLICATE_API_TOKEN",
      "models": ["my-model"],
      "weight": 1.0,
      "aliases": {
        "my-model": "owner/my-deployment-name"
      },
      "replicate_key_config": {
        "use_deployments_endpoint": true
      }
    }
  ]
}
```

Usage:

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "replicate/my-model",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

## Prediction Modes

## Sync Mode

Bifrost uses sync mode with the Prefer: wait header if it is present in the request headers. The request blocks until the prediction completes or times out (default 60 seconds).

How it works:

1. Creates prediction with Prefer: wait=60 header
2. Replicate holds connection open for up to 60 seconds
3. If prediction completes within timeout, returns result immediately
4. If timeout expires, falls back to polling mode

## Async Mode (Polling)

It is the default mode of Replicate predictions. Bifrost automatically polls the prediction URL every 2 seconds until completion.

Status Flow: starting → processing → succeeded/failed/canceled

## Message Conversion

System Messages: Extracted from messages array and concatenated into system_prompt field.

User/Assistant Messages: Preserved as conversation context. Text content from content blocks is concatenated with newlines.

Image Content: Non-base64 image URLs from message content blocks are extracted and passed as image_input array.

```json theme={null}
// Input
{
  "messages": [
    {"role": "system", "content": "You are helpful"},
    {"role": "user", "content": "Hello"}
  ]
}

// Converted to Replicate format
{
  "input": {
    "system_prompt": "You are helpful",
    "prompt": "Hello",
    "messages": [...] // Original messages array also included
  }
}
```

## System Prompt Filtering

Important: Not all Replicate models support the system_prompt field. For unsupported models, the system prompt is automatically prepended to the conversation prompt.

Models without system\_prompt support:

* meta/meta-llama-3-8b
* meta/llama-2-70b
* openai/gpt-oss-20b
* openai/o1-mini
* xai/grok-4
* All deepseek-ai/deepseek* models (e.g., deepseek-r1, deepseek-v3)

## Model-Specific Parameters

Use extra_params to pass model-specific parameters. These are flattened into the input object:

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "replicate/meta/llama-2-7b-chat",
>     "messages": [{"role": "user", "content": "Hello"}],
>     "temperature": 0.7,
>     "top_k": 50,
>     "repetition_penalty": 1.1,
>     "min_new_tokens": 10
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
>     Provider: schemas.Replicate,
>     Model:    "meta/llama-2-7b-chat",
>     Input:    messages,
>     Params: &schemas.ChatParameters{
>         Temperature: schemas.Ptr(0.7),
>         ExtraParams: map[string]interface{}{
>             "top_k": 50,
>             "repetition_penalty": 1.1,
>             "min_new_tokens": 10,
>         },
>     },
> })
> ```

> [!WARNING]
>
> Model Schema Discovery: Each Replicate model has unique parameters. Check the model's documentation on replicate.com or use the OpenAPI schema from the model version to discover available parameters.
