---
title: "What is an integration?"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/what-is-an-integration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use What is an integration?."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-what-is-an-integration-2.md
---

# What is an integration?

> Source: https://docs.getbifrost.ai/integrations/what-is-an-integration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use What is an integration?.

> Protocol adapters that translate between Bifrost's unified API and provider-specific API formats like OpenAI, Anthropic, and Google GenAI.

## Overview

An integration is a protocol adapter that translates between Bifrost's unified API and provider-specific API formats. Each integration handles request transformation, response normalization, and error mapping between the external API contract and Bifrost's internal processing pipeline.

Integrations enable you to utilize Bifrost's features like governance, MCP tools, load balancing, semantic caching, multi-provider support, and more, all while preserving your existing SDK-based architecture. Bifrost handles all the overhead of structure conversion, requiring only a single URL change to switch from direct provider APIs to Bifrost's gateway.

Bifrost converts the request/response format of the provider API to the Bifrost API format based on the integration used, so you don't have to.

## Quick Migration

### Before (Direct Provider)

```python theme={null}
import openai

client = openai.OpenAI(
    api_key="<YOUR-OPENAI-API-KEY>"
)
```

### After (Bifrost)

```python {4} theme={null}
import openai

client = openai.OpenAI(
    base_url="http://localhost:8080/openai",  # Point to Bifrost
    api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
)
```

That's it! Your application now benefits from Bifrost's features with no other changes.

## Supported Integrations

1. [OpenAI](https://docs.getbifrost.ai/integrations/openai-sdk)
2. [Anthropic](https://docs.getbifrost.ai/integrations/anthropic-sdk)
3. [Google GenAI](https://docs.getbifrost.ai/integrations/genai-sdk)
4. [LiteLLM](by-subject/bifrost/integrations/bifrost-integrations-litellm-sdk.md)
5. [Langchain](by-subject/bifrost/integrations/bifrost-integrations-langchain-sdk.md)
6. [AWS Bedrock](https://docs.getbifrost.ai/integrations/bedrock-sdk)
7. [Cohere](https://docs.getbifrost.ai/integrations/cohere-sdk)
8. [ElevenLabs](by-subject/bifrost/integrations/bifrost-integrations-elevenlabs-sdk-overview.md)

## Provider-Prefixed Models

Use multiple providers seamlessly by prefixing model names with the provider:

> [tab] OpenAI
>
> ```python theme={null}
> import openai
>
> # Single client, multiple providers
> client = openai.OpenAI(
>     base_url="http://localhost:8080/openai",
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
> )
>
> # OpenAI models
> response1 = client.chat.completions.create(
>     model="gpt-4o-mini", # (default OpenAI since it's OpenAI's SDK)
>     messages=[{"role": "user", "content": "Hello!"}]
> )
> ```

> [tab] Anthropic
>
> ```python theme={null}
> import openai
>
> # Anthropic models using OpenAI SDK format
> response2 = client.chat.completions.create(
>     model="anthropic/claude-3-sonnet-20240229",
>     messages=[{"role": "user", "content": "Hello!"}]
> )
> ```

> [tab] Azure
>
> ```python theme={null}
> import openai
>
> # Azure models
> response4 = client.chat.completions.create(
>     model="azure/gpt-4o",
>     messages=[{"role": "user", "content": "Hello!"}]
> )
> ```

> [tab] Vertex
>
> ```python theme={null}
> import openai
>
> # Google Vertex models
> response3 = client.chat.completions.create(
>     model="vertex/gemini-pro",
>     messages=[{"role": "user", "content": "Hello!"}]
> )
> ```

> [tab] Ollama
>
> ```python theme={null}
> import openai
>
> # Local Ollama models
> response5 = client.chat.completions.create(
>     model="ollama/llama3.1:8b",
>     messages=[{"role": "user", "content": "Hello!"}]
> )
> ```
