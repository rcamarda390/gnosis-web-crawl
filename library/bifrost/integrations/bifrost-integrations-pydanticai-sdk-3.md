---
title: "Pydantic AI SDK: Multi-turn Conversations"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/pydanticai-sdk.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Pydantic AI SDK: Multi-turn Conversations."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-pydanticai-sdk.md
  - by-subject/bifrost/integrations/bifrost-integrations-pydanticai-sdk-2.md
---

# Pydantic AI SDK

> Source: https://docs.getbifrost.ai/integrations/pydanticai-sdk.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Pydantic AI SDK: Multi-turn Conversations.

## Multi-turn Conversations

Maintain conversation history across multiple turns:

> [tab] Python
>
> ```python {6} theme={null}
> from pydantic_ai import Agent
> from pydantic_ai.models.openai import OpenAIChatModel
> from pydantic_ai.providers.openai import OpenAIProvider
>
> # Configure Bifrost
> provider = OpenAIProvider(base_url="http://localhost:8080/pydanticai/v1")
> model = OpenAIChatModel("gpt-4o-mini", provider=provider)
>
> agent = Agent(model, instructions="Remember context from previous messages.")
>
> # First turn
> result1 = agent.run_sync("My name is Alice and I live in Paris.")
>
> # Second turn - pass message history to maintain context
> result2 = agent.run_sync(
>     "What is my name and where do I live?",
>     message_history=result1.all_messages()
> )
>
> print(result2.output)  # Should mention Alice and Paris
> ```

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

## Next Steps

* [Governance Features](https://docs.getbifrost.ai/features/governance) - Virtual keys and team management
* [Semantic Caching](by-subject/bifrost/features/bifrost-features-semantic-caching.md) - Intelligent response caching
* [Configuration](https://docs.getbifrost.ai/quickstart/README) - Provider setup and API key management
