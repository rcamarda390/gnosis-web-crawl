---
title: "Pydantic AI SDK"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/pydanticai-sdk.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Pydantic AI SDK."
relates_to: ["bifrost-integrations-pydanticai-sdk-2"]
---

# Pydantic AI SDK

> Source: https://docs.getbifrost.ai/integrations/pydanticai-sdk.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Pydantic AI SDK.

> Use Bifrost as a drop-in proxy for Pydantic AI agents with zero code changes.

Pydantic AI is a Python agent framework that brings FastAPI-like ergonomics to GenAI development. Since Pydantic AI uses standard provider SDKs under the hood, Bifrost adds enterprise features like governance, semantic caching, MCP tools, observability, etc, on top of your existing agent setup.

**Endpoint:** `/pydanticai`

<Warning>
  **Provider Compatibility:** This integration only works for AI providers that both Pydantic AI and Bifrost support. Currently supported: OpenAI, Anthropic, and Google Gemini.
</Warning>

***

## Setup

<Tabs group="pydanticai-sdk">
  <Tab title="Python">
    ```python {7-8} theme={null}
    from pydantic_ai import Agent
    from pydantic_ai.models.openai import OpenAIChatModel
    from pydantic_ai.providers.openai import OpenAIProvider

    # Configure provider to use Bifrost
    provider = OpenAIProvider(
        base_url="http://localhost:8080/pydanticai/v1",  # Point to Bifrost
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
    )
    model = OpenAIChatModel("gpt-4o-mini", provider=provider)

    # Create agent with Bifrost-routed model
    agent = Agent(model, instructions="Be concise and helpful.")

    result = agent.run_sync("Hello! How are you?")
    print(result.output)
    ```
  </Tab>
</Tabs>

***

## Provider/Model Usage Examples

Your existing Pydantic AI provider switching works unchanged through Bifrost:

<Tabs group="pydanticai-sdk">
  <Tab title="Python">
    ```python {7,10,14} theme={null}
    from pydantic_ai import Agent
    from pydantic_ai.models.openai import OpenAIChatModel
    from pydantic_ai.models.anthropic import AnthropicModel
    from pydantic_ai.models.google import GoogleModel
    from pydantic_ai.providers.openai import OpenAIProvider
    from pydantic_ai.providers.anthropic import AnthropicProvider
    from pydantic_ai.providers.google import GoogleProvider

    base_url = "http://localhost:8080/pydanticai"

    # OpenAI models via Pydantic AI
    openai_provider = OpenAIProvider(base_url=f"{base_url}/v1")
    openai_model = OpenAIChatModel("gpt-4o-mini", provider=openai_provider)
    openai_agent = Agent(openai_model)

    # Anthropic models via Pydantic AI
    # Note: Anthropic SDK adds /v1 internally, so we don't append it here
    anthropic_provider = AnthropicProvider(base_url=base_url)
    anthropic_model = AnthropicModel("claude-3-haiku-20240307", provider=anthropic_provider)
    anthropic_agent = Agent(anthropic_model)

    # Google Gemini models via Pydantic AI
    # Replace with your actual Bifrost virtual key.
    google_provider = GoogleProvider(base_url=base_url, api_key="<YOUR-BIFROST-VIRTUAL-KEY>")
    google_model = GoogleModel("gemini-2.0-flash", provider=google_provider)
    google_agent = Agent(google_model)

    # All work the same way
    openai_result = openai_agent.run_sync("Hello GPT!")
    anthropic_result = anthropic_agent.run_sync("Hello Claude!")
    gemini_result = google_agent.run_sync("Hello Gemini!")

    print(openai_result.output)
    print(anthropic_result.output)
    print(gemini_result.output)
    ```
  </Tab>
</Tabs>

***
