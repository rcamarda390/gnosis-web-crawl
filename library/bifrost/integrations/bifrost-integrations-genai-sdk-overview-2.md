---
title: "Overview: Provider/Model Usage Examples (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/genai-sdk/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview: Provider/Model Usage Examples (cont. 1)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-overview.md
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/genai-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview: Provider/Model Usage Examples (cont. 1).

## Provider/Model Usage Examples (cont. 1)

> [tab] JavaScript
>
> ```javascript theme={null}
> import { GoogleGenerativeAI } from "@google/generative-ai";
>
> // Replace with your actual Bifrost virtual key.
> const genAI = new GoogleGenerativeAI("<YOUR-BIFROST-VIRTUAL-KEY>", {
>   baseUrl: "http://localhost:8080/genai",
> });
>
> // Google Vertex models (default)
> const geminiModel = genAI.getGenerativeModel({ model: "gemini-1.5-flash" });
> const vertexResponse = await geminiModel.generateContent("Hello from Gemini!");
>
> // OpenAI models via GenAI SDK format
> const openaiModel = genAI.getGenerativeModel({ model: "openai/gpt-4o-mini" });
> const openaiResponse = await openaiModel.generateContent("Hello from OpenAI!");
>
> // Anthropic models via GenAI SDK format
> const anthropicModel = genAI.getGenerativeModel({ model: "anthropic/claude-3-sonnet-20240229" });
> const anthropicResponse = await anthropicModel.generateContent("Hello from Claude!");
>
> // Azure models
> const azureModel = genAI.getGenerativeModel({ model: "azure/gpt-4o" });
> const azureResponse = await azureModel.generateContent("Hello from Azure!");
>
> // Local Ollama models
> const ollamaModel = genAI.getGenerativeModel({ model: "ollama/llama3.1:8b" });
> const ollamaResponse = await ollamaModel.generateContent("Hello from Ollama!");
> ```

## Adding Custom Headers

Pass custom headers required by Bifrost plugins (like governance, telemetry, etc.):

> [tab] Python
>
> ```python theme={null}
> from google import genai
> from google.genai.types import HttpOptions
>
> # Configure client with custom headers
> client = genai.Client(
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
>     http_options=HttpOptions(
>         base_url="http://localhost:8080/genai",
>         headers={
>             "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key for governance.
>         }
>     )
> )
>
> response = client.models.generate_content(
>     model="gemini-1.5-flash",
>     contents="Hello with custom headers!"
> )
> ```

> [tab] JavaScript
>
> ```javascript theme={null}
> import { GoogleGenerativeAI } from "@google/generative-ai";
>
> // Configure client with custom headers
> // Replace with your actual Bifrost virtual key.
> const genAI = new GoogleGenerativeAI("<YOUR-BIFROST-VIRTUAL-KEY>", {
>   baseUrl: "http://localhost:8080/genai",
>   customHeaders: {
>     "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key for governance.
>   },
> });
>
> const model = genAI.getGenerativeModel({ model: "gemini-1.5-flash" });
> const response = await model.generateContent("Hello with custom headers!");
> ```

## Dynamic Thinking Budget

When thinkingConfig.thinkingBudget is set to -1, Bifrost handles it differently per provider:

* Gemini: Preserves -1 for native dynamic thinking support
* Anthropic, Bedrock, Cohere: Converts to minimum reasoning budget value (1024)
* OpenAI: Converts to medium reasoning effort

```python theme={null}
response = client.models.glenerate_content(
    model="gemini-2.5-flash",
    contents="Complex reasoning task",
    config={
        "thinking_config": {
            "include_thoughts": true,
            "thinking_budget": -1  # Dynamic thinking
        }
    }
)
```

## Supported Features

The Google GenAI integration supports all features that are available in both the Google GenAI SDK and Bifrost core functionality. If the Google GenAI SDK supports a feature and Bifrost supports it, the integration will work seamlessly.

## Next Steps

* [OpenAI SDK](by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-overview.md) - GPT integration patterns
* [Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) - Bifrost setup and configuration
* [Core Features](https://docs.getbifrost.ai/features/) - Advanced Bifrost capabilities
