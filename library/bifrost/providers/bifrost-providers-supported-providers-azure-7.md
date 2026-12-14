---
title: "Azure: OpenAI Models"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Azure: OpenAI Models."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-6.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-8.md
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Azure: OpenAI Models.

## OpenAI Models

When using OpenAI models (GPT-4, GPT-4 Turbo, GPT-3.5-Turbo, etc.), Bifrost passes through OpenAI-compatible parameters directly.

### Parameter Mapping for OpenAI

All OpenAI-standard parameters are supported. Refer to [OpenAI documentation](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md) for detailed conversion details.

## Anthropic Models

When using Anthropic models through Azure (Claude 3 family), Bifrost converts requests to Anthropic format.

### Parameter Mapping for Anthropic

All Anthropic-standard parameters are supported with special handling:

* Reasoning/Thinking: reasoning parameters converted to Anthropic's thinking structure
* System messages: Extracted and placed in separate system field
* Tool message grouping: Consecutive tool messages merged

Refer to [Anthropic documentation](by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic.md) for detailed conversion details.

### Special Notes for Azure + Anthropic

* API version automatically set to 2023-06-01 for Anthropic models
* Endpoints use /anthropic/v1/ paths internally
* Authentication uses x-api-key header for Anthropic models
* Minimum reasoning budget: 1024 tokens

## Streaming

Streaming uses OpenAI or Anthropic format depending on model type:

* OpenAI models: Standard OpenAI streaming with chat.completion.chunk events
* Anthropic models: Anthropic streaming format with content blocks

## 2. Responses API

The Responses API is available for both OpenAI and Anthropic models on Azure using the /openai/v1/responses endpoint.

## Core Parameter Mapping

| Parameter | Azure Handling | Notes |
| - | - | - |
| instructions | Becomes system message | Model-specific conversion |
| input | Converted to user message(s) | String or array support |
| max_output_tokens | Model-specific field mapping | OpenAI vs Anthropic conversion |
| All other params | Model-specific conversion | Converted per underlying provider |

## OpenAI Models

For OpenAI models (GPT-4, etc.), conversion follows OpenAI's Responses API format.

## Anthropic Models

For Anthropic models (Claude, etc.), conversion follows Anthropic's message format:

* instructions becomes system message
* reasoning mapped to thinking structure

## Endpoint Configuration

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/responses \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "azure/claude-3-sonnet",
>     "input": "Hello, how are you?",
>     "instructions": "You are a helpful assistant",
>     "deployment": "my-claude-deployment",
>     "endpoint": "https://my-org.openai.azure.com"
>   }' \
>   -H "api-key: YOUR_AZURE_API_KEY"
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ResponsesRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostResponsesRequest{
>     Provider: schemas.Azure,
>     Model:    "claude-3-sonnet",
>     Input:    messages,
>     Params: &schemas.ResponsesParameters{
>         Instructions: schemas.Ptr("You are a helpful assistant"),
>     },
> })
> ```

## Special Handling

* Uses /openai/v1/responses endpoint
* All request body conversions handled automatically
* Supports raw request body passthrough for advanced cases

OpenAI Models - gpt-oss Special Message Handling:
For OpenAI models through Azure, see [OpenAI Responses API documentation](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md) for details on special gpt-oss model handling regarding reasoning conversion (summaries vs. content blocks).

Anthropic Models:
Refer to [Anthropic Responses API](by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic.md) for parameter details.

## 3. Embeddings

Embeddings are supported for OpenAI models only (not available for Anthropic models on Azure).
