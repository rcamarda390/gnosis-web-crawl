---
title: "Pydantic AI SDK: Streaming Responses"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/pydanticai-sdk.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Pydantic AI SDK: Streaming Responses."
relates_to: ["bifrost-integrations-pydanticai-sdk", "bifrost-integrations-pydanticai-sdk-2"]
---

# Pydantic AI SDK

> Source: https://docs.getbifrost.ai/integrations/pydanticai-sdk.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Pydantic AI SDK: Streaming Responses.

## Streaming Responses

Stream responses in real-time for better UX:

<Tabs group="pydanticai-sdk">
  <Tab title="Python">
    ```python {7} theme={null}
    import asyncio
    from pydantic_ai import Agent
    from pydantic_ai.models.openai import OpenAIChatModel
    from pydantic_ai.providers.openai import OpenAIProvider

    # Configure Bifrost
    provider = OpenAIProvider(base_url="http://localhost:8080/pydanticai/v1")
    model = OpenAIChatModel("gpt-4o-mini", provider=provider)

    agent = Agent(model, instructions="Tell engaging stories.")

    async def stream_story():
        async with agent.run_stream("Tell me a short story about a robot.") as response:
            async for chunk in response.stream_text():
                print(chunk, end="", flush=True)
        print()  # Newline at end

    asyncio.run(stream_story())
    ```
  </Tab>
</Tabs>

***

## Adding Custom Headers

Add Bifrost-specific headers for governance and tracking:

<Tabs group="pydanticai-sdk">
  <Tab title="Python">
    ```python {15} theme={null}
    from httpx import AsyncClient
    from pydantic_ai import Agent
    from pydantic_ai.models.openai import OpenAIChatModel
    from pydantic_ai.providers.openai import OpenAIProvider

    # Create HTTP client with custom headers
    http_client = AsyncClient(
        headers={
            "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        }
    )

    # Configure provider with custom client
    provider = OpenAIProvider(
        base_url="http://localhost:8080/pydanticai/v1",
        http_client=http_client
    )
    model = OpenAIChatModel("gpt-4o-mini", provider=provider)

    agent = Agent(model)
    result = agent.run_sync("Hello!")
    print(result.output)
    ```
  </Tab>
</Tabs>

***

## Multi-turn Conversations

Maintain conversation history across multiple turns:

<Tabs group="pydanticai-sdk">
  <Tab title="Python">
    ```python {6} theme={null}
    from pydantic_ai import Agent
    from pydantic_ai.models.openai import OpenAIChatModel
    from pydantic_ai.providers.openai import OpenAIProvider

    # Configure Bifrost
    provider = OpenAIProvider(base_url="http://localhost:8080/pydanticai/v1")
    model = OpenAIChatModel("gpt-4o-mini", provider=provider)

    agent = Agent(model, instructions="Remember context from previous messages.")

    # First turn
    result1 = agent.run_sync("My name is Alice and I live in Paris.")

    # Second turn - pass message history to maintain context
    result2 = agent.run_sync(
        "What is my name and where do I live?",
        message_history=result1.all_messages()
    )

    print(result2.output)  # Should mention Alice and Paris
    ```
  </Tab>
</Tabs>

***

## Supported Features

The Pydantic AI integration supports all features available in both the Pydantic AI SDK and Bifrost core functionality:

| Feature | Supported |
| - | - |
| Chat Completions | ✅ |
| Tool/Function Calling | ✅ |
| Structured Output | ✅ |
| Streaming | ✅ |
| Multi-turn Conversations | ✅ |
| Dependency Injection | ✅ |
| OpenAI Models | ✅ |
| Anthropic Models | ✅ |
| Google Gemini Models | ✅ |
| Embeddings | ✅ |
| Speech/TTS | ✅ |
| Transcription | ✅ |

Your existing Pydantic AI agents work seamlessly with Bifrost's enterprise features. 😄

***

## Next Steps

* **[Governance Features](../features/governance)** - Virtual keys and team management
* **[Semantic Caching](../features/semantic-caching)** - Intelligent response caching
* **[Configuration](../quickstart/README)** - Provider setup and API key management

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
