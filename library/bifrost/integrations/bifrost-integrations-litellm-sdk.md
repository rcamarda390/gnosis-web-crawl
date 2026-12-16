---
title: "LiteLLM SDK"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/litellm-sdk.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use LiteLLM SDK."
relates_to:
---

# LiteLLM SDK

> Source: https://docs.getbifrost.ai/integrations/litellm-sdk.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use LiteLLM SDK.

> Use Bifrost as a drop-in proxy for LiteLLM applications with zero code changes.

Since LiteLLM already provides multi-provider abstraction, Bifrost adds enterprise features like governance, semantic caching, MCP tools, observability, etc, on top of your existing setup.

Endpoint: /litellm

> [!WARNING]
>
> Provider Compatibility: This integration only works for AI providers that both LiteLLM and Bifrost support. If you're using a provider specific to LiteLLM that Bifrost doesn't support (or vice versa), those requests will fail.

## Setup

> [tab] Python
>
> ```python {7} theme={null}
> from litellm import completion
>
> # Configure client to use Bifrost
> response = completion(
>     model="gpt-4o-mini",
>     messages=[{"role": "user", "content": "Hello!"}],
>     base_url="http://localhost:8080/litellm"  # Point to Bifrost
> )
>
> print(response.choices[0].message.content)
> ```

## Provider/Model Usage Examples

Your existing LiteLLM provider switching works unchanged through Bifrost:

> [tab] Python
>
> ```python {4} theme={null}
> from litellm import completion
>
> # All your existing LiteLLM patterns work the same
> base_url = "http://localhost:8080/litellm"
>
> # OpenAI models
> openai_response = completion(
>     model="gpt-4o-mini",
>     messages=[{"role": "user", "content": "Hello GPT!"}],
>     base_url=base_url
> )
>
> # Anthropic models
> anthropic_response = completion(
>     model="claude-3-sonnet-20240229",
>     messages=[{"role": "user", "content": "Hello Claude!"}],
>     base_url=base_url
> )
>
> # Google models
> google_response = completion(
>     model="gemini/gemini-1.5-flash",
>     messages=[{"role": "user", "content": "Hello Gemini!"}],
>     base_url=base_url
> )
>
> # Azure models
> azure_response = completion(
>     model="azure/gpt-4o",
>     messages=[{"role": "user", "content": "Hello Azure!"}],
>     base_url=base_url
> )
> ```

## Adding Custom Headers

Add Bifrost-specific headers for governance and tracking:

> [tab] Python
>
> ```python theme={null}
> from litellm import completion
>
> # Add custom headers for Bifrost features
> response = completion(
>     model="gpt-4o-mini",
>     messages=[{"role": "user", "content": "Hello!"}],
>     base_url="http://localhost:8080/litellm",
>     extra_headers={
>         "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>",          # Replace with your actual Bifrost virtual key.
>     }
> )
>
> print(response.choices[0].message.content)
> ```

## Supported Features

The LiteLLM integration supports all features that are available in both the LiteLLM SDK and Bifrost core functionality. Your existing LiteLLM code works seamlessly with Bifrost's enterprise features. 😄

## Next Steps

* [Governance Features](https://docs.getbifrost.ai/features/governance) - Virtual keys and team management
* [Semantic Caching](by-subject/bifrost/features/bifrost-features-semantic-caching.md) - Intelligent response caching
* [Configuration](https://docs.getbifrost.ai/quickstart/README) - Provider setup and API key management
