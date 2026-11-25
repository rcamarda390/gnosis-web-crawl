---
title: "Pydantic AI SDK: Tools with Dependency Injection"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/pydanticai-sdk.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Pydantic AI SDK: Tools with Dependency Injection."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-pydanticai-sdk.md
  - by-subject/bifrost/integrations/bifrost-integrations-pydanticai-sdk-3.md
---

# Pydantic AI SDK

> Source: https://docs.getbifrost.ai/integrations/pydanticai-sdk.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Pydantic AI SDK: Tools with Dependency Injection.

## Tools with Dependency Injection

Use RunContext to pass dependencies to your tools:

> [tab] Python
>
> ```python {12} theme={null}
> from pydantic_ai import Agent, RunContext, Tool
> from pydantic_ai.models.openai import OpenAIChatModel
> from pydantic_ai.providers.openai import OpenAIProvider
> from dataclasses import dataclass
>
> @dataclass
> class UserContext:
>     user_id: int
>     user_name: str
>
> # Configure Bifrost
> provider = OpenAIProvider(base_url="http://localhost:8080/pydanticai/v1")
> model = OpenAIChatModel("gpt-4o-mini", provider=provider)
>
> def get_user_info(ctx: RunContext[UserContext]) -> str:
>     """Get information about the current user."""
>     return f"User: {ctx.deps.user_name} (ID: {ctx.deps.user_id})"
>
> agent = Agent(
>     model,
>     deps_type=UserContext,
>     tools=[Tool(get_user_info, takes_ctx=True)],
>     instructions="You can look up user information."
> )
>
> # Pass dependencies at runtime
> deps = UserContext(user_id=123, user_name="Alice")
> result = agent.run_sync("What is my user information?", deps=deps)
> print(result.output)
> ```

## Structured Output

Define response types using Pydantic models:

> [tab] Python
>
> ```python {13} theme={null}
> from pydantic import BaseModel, Field
> from pydantic_ai import Agent
> from pydantic_ai.models.openai import OpenAIChatModel
> from pydantic_ai.providers.openai import OpenAIProvider
>
> # Define structured output type
> class CityInfo(BaseModel):
>     city: str = Field(description="Name of the city")
>     country: str = Field(description="Country where the city is located")
>     population: int = Field(description="Approximate population")
>
> # Configure Bifrost
> provider = OpenAIProvider(base_url="http://localhost:8080/pydanticai/v1")
> model = OpenAIChatModel("gpt-4o-mini", provider=provider)
>
> # Agent with typed output
> agent = Agent(
>     model,
>     output_type=CityInfo,
>     instructions="Extract city information from user queries."
> )
>
> result = agent.run_sync("Tell me about Tokyo, Japan")
>
> # result.output is typed as CityInfo
> print(f"City: {result.output.city}")
> print(f"Country: {result.output.country}")
> print(f"Population: {result.output.population}")
> ```

## Streaming Responses

Stream responses in real-time for better UX:

> [tab] Python
>
> ```python {7} theme={null}
> import asyncio
> from pydantic_ai import Agent
> from pydantic_ai.models.openai import OpenAIChatModel
> from pydantic_ai.providers.openai import OpenAIProvider
>
> # Configure Bifrost
> provider = OpenAIProvider(base_url="http://localhost:8080/pydanticai/v1")
> model = OpenAIChatModel("gpt-4o-mini", provider=provider)
>
> agent = Agent(model, instructions="Tell engaging stories.")
>
> async def stream_story():
>     async with agent.run_stream("Tell me a short story about a robot.") as response:
>         async for chunk in response.stream_text():
>             print(chunk, end="", flush=True)
>     print()  # Newline at end
>
> asyncio.run(stream_story())
> ```

## Adding Custom Headers

Add Bifrost-specific headers for governance and tracking:

> [tab] Python
>
> ```python {15} theme={null}
> from httpx import AsyncClient
> from pydantic_ai import Agent
> from pydantic_ai.models.openai import OpenAIChatModel
> from pydantic_ai.providers.openai import OpenAIProvider
>
> # Create HTTP client with custom headers
> http_client = AsyncClient(
>     headers={
>         "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
>     }
> )
>
> # Configure provider with custom client
> provider = OpenAIProvider(
>     base_url="http://localhost:8080/pydanticai/v1",
>     http_client=http_client
> )
> model = OpenAIChatModel("gpt-4o-mini", provider=provider)
>
> agent = Agent(model)
> result = agent.run_sync("Hello!")
> print(result.output)
> ```
