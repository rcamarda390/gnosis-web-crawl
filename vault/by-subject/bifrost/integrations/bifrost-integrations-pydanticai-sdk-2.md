---
title: "Pydantic AI SDK: Tool Calling"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/pydanticai-sdk.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Pydantic AI SDK: Tool Calling."
relates_to: ["bifrost-integrations-pydanticai-sdk", "bifrost-integrations-pydanticai-sdk-3"]
---

# Pydantic AI SDK

> Source: https://docs.getbifrost.ai/integrations/pydanticai-sdk.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Pydantic AI SDK: Tool Calling.

## Tool Calling

Pydantic AI's powerful tool system works seamlessly through Bifrost:

<Tabs group="pydanticai-sdk">
  <Tab title="Python">
    ```python {7} theme={null}
    from pydantic_ai import Agent, RunContext, Tool
    from pydantic_ai.models.openai import OpenAIChatModel
    from pydantic_ai.providers.openai import OpenAIProvider
    from dataclasses import dataclass

    # Configure Bifrost
    provider = OpenAIProvider(base_url="http://localhost:8080/pydanticai/v1")
    model = OpenAIChatModel("gpt-4o-mini", provider=provider)

    # Define tools as functions
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is 72°F and sunny."

    def calculate(expression: str) -> str:
        """Perform a mathematical calculation."""
        result = eval(expression)  # Use safe evaluation in production
        return f"The result is {result}"

    # Create agent with tools
    agent = Agent(
        model,
        tools=[get_weather, calculate],
        instructions="You can check weather and do calculations."
    )

    result = agent.run_sync("What's the weather in Boston?")
    print(result.output)
    ```
  </Tab>
</Tabs>

***

## Tools with Dependency Injection

Use `RunContext` to pass dependencies to your tools:

<Tabs group="pydanticai-sdk">
  <Tab title="Python">
    ```python {12} theme={null}
    from pydantic_ai import Agent, RunContext, Tool
    from pydantic_ai.models.openai import OpenAIChatModel
    from pydantic_ai.providers.openai import OpenAIProvider
    from dataclasses import dataclass

    @dataclass
    class UserContext:
        user_id: int
        user_name: str

    # Configure Bifrost
    provider = OpenAIProvider(base_url="http://localhost:8080/pydanticai/v1")
    model = OpenAIChatModel("gpt-4o-mini", provider=provider)

    def get_user_info(ctx: RunContext[UserContext]) -> str:
        """Get information about the current user."""
        return f"User: {ctx.deps.user_name} (ID: {ctx.deps.user_id})"

    agent = Agent(
        model,
        deps_type=UserContext,
        tools=[Tool(get_user_info, takes_ctx=True)],
        instructions="You can look up user information."
    )

    # Pass dependencies at runtime
    deps = UserContext(user_id=123, user_name="Alice")
    result = agent.run_sync("What is my user information?", deps=deps)
    print(result.output)
    ```
  </Tab>
</Tabs>

***

## Structured Output

Define response types using Pydantic models:

<Tabs group="pydanticai-sdk">
  <Tab title="Python">
    ```python {13} theme={null}
    from pydantic import BaseModel, Field
    from pydantic_ai import Agent
    from pydantic_ai.models.openai import OpenAIChatModel
    from pydantic_ai.providers.openai import OpenAIProvider

    # Define structured output type
    class CityInfo(BaseModel):
        city: str = Field(description="Name of the city")
        country: str = Field(description="Country where the city is located")
        population: int = Field(description="Approximate population")

    # Configure Bifrost
    provider = OpenAIProvider(base_url="http://localhost:8080/pydanticai/v1")
    model = OpenAIChatModel("gpt-4o-mini", provider=provider)

    # Agent with typed output
    agent = Agent(
        model,
        output_type=CityInfo,
        instructions="Extract city information from user queries."
    )

    result = agent.run_sync("Tell me about Tokyo, Japan")

    # result.output is typed as CityInfo
    print(f"City: {result.output.city}")
    print(f"Country: {result.output.country}")
    print(f"Population: {result.output.population}")
    ```
  </Tab>
</Tabs>

***
