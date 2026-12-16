---
title: "Overview: Provider/Model Usage Examples (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/anthropic-sdk/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview: Provider/Model Usage Examples (cont. 1)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-anthropic-sdk-overview.md
  - by-subject/bifrost/integrations/bifrost-integrations-anthropic-sdk-overview-3.md
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/anthropic-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview: Provider/Model Usage Examples (cont. 1).

## Provider/Model Usage Examples (cont. 1)

> [tab] JavaScript
>
> ```javascript theme={null}
> import Anthropic from "@anthropic-ai/sdk";
>
> const anthropic = new Anthropic({
>   baseURL: "http://localhost:8080/anthropic",
>   apiKey: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
> });
>
> // Anthropic models (default)
> const anthropicResponse = await anthropic.messages.create({
>   model: "claude-3-sonnet-20240229",
>   max_tokens: 1000,
>   messages: [{ role: "user", content: "Hello from Claude!" }],
> });
>
> // OpenAI models via Anthropic SDK format
> const openaiResponse = await anthropic.messages.create({
>   model: "openai/gpt-4o-mini",
>   max_tokens: 1000,
>   messages: [{ role: "user", content: "Hello from OpenAI!" }],
> });
>
> // Google Vertex models via Anthropic SDK format
> const vertexResponse = await anthropic.messages.create({
>   model: "vertex/gemini-pro",
>   max_tokens: 1000,
>   messages: [{ role: "user", content: "Hello from Gemini!" }],
> });
>
> // Azure models
> const azureResponse = await anthropic.messages.create({
>   model: "azure/gpt-4o",
>   max_tokens: 1000,
>   messages: [{ role: "user", content: "Hello from Azure!" }],
> });
>
> // Local Ollama models
> const ollamaResponse = await anthropic.messages.create({
>   model: "ollama/llama3.1:8b",
>   max_tokens: 1000,
>   messages: [{ role: "user", content: "Hello from Ollama!" }],
> });
> ```

## Adding Custom Headers

Pass custom headers required by Bifrost plugins (like governance, telemetry, etc.):

> [tab] Python
>
> ```python theme={null}
> import anthropic
>
> client = anthropic.Anthropic(
>     base_url="http://localhost:8080/anthropic",
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
>     default_headers={
>         "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
>     }
> )
>
> response = client.messages.create(
>     model="claude-3-sonnet-20240229",
>     max_tokens=1000,
>     messages=[{"role": "user", "content": "Hello with custom headers!"}]
> )
> ```

> [tab] JavaScript
>
> ```javascript theme={null}
> import Anthropic from "@anthropic-ai/sdk";
>
> const anthropic = new Anthropic({
>   baseURL: "http://localhost:8080/anthropic",
>   apiKey: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
>   defaultHeaders: {
>     "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
>   },
> });
>
> const response = await anthropic.messages.create({
>   model: "claude-3-sonnet-20240229",
>   max_tokens: 1000,
>   messages: [{ role: "user", content: "Hello with custom headers!" }],
> });
> ```

## Async Inference

Submit inference requests asynchronously and poll for results later using the x-bf-async header. This is useful for long-running requests where you don't want to hold a connection open. See [Async Inference](by-subject/bifrost/features/bifrost-features-async-inference.md) for full details.

> [!NOTE]
>
> Async inference requires a [Logs Store](by-subject/bifrost/features/bifrost-features-observability-default.md) to be configured and is not compatible with streaming.
