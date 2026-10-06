---
title: "Langchain SDK"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/langchain-sdk.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Langchain SDK."
relates_to: ["bifrost-integrations-langchain-sdk-2"]
---

# Langchain SDK

> Source: https://docs.getbifrost.ai/integrations/langchain-sdk.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Langchain SDK.

> Use Bifrost as a drop-in proxy for Langchain applications with zero code changes.

Since Langchain already provides multi-provider abstraction and chaining capabilities, Bifrost adds enterprise features like governance, semantic caching, MCP tools, observability, etc, on top of your existing setup.

**Endpoint:** `/langchain`

<Warning>
  **Provider Compatibility:** This integration only works for AI providers that both Langchain and Bifrost support. If you're using a provider specific to Langchain that Bifrost doesn't support (or vice versa), those requests will fail.
</Warning>

***

## Setup

<Tabs group="langchain-sdk">
  <Tab title="Python">
    ```python {7} theme={null}
    from langchain_openai import ChatOpenAI
    from langchain_core.messages import HumanMessage

    # Configure client to use Bifrost
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        openai_api_base="http://localhost:8080/langchain",  # Point to Bifrost
        openai_api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
    )

    response = llm.invoke([HumanMessage(content="Hello!")])
    print(response.content)
    ```
  </Tab>

  <Tab title="JavaScript">
    ```javascript {7} theme={null}
    import { ChatOpenAI } from "@langchain/openai";

    // Configure client to use Bifrost
    const llm = new ChatOpenAI({
      model: "gpt-4o-mini",
      configuration: {
        baseURL: "http://localhost:8080/langchain",  // Point to Bifrost
      },
      openAIApiKey: "<YOUR-BIFROST-VIRTUAL-KEY>" // Replace with your actual Bifrost virtual key.
    });

    const response = await llm.invoke("Hello!");
    console.log(response.content);
    ```
  </Tab>
</Tabs>

***

## Provider/Model Usage Examples

Your existing Langchain provider switching works unchanged through Bifrost:

<Tabs group="langchain-sdk">
  <Tab title="Python">
    ```python theme={null}
    from langchain_openai import ChatOpenAI
    from langchain_anthropic import ChatAnthropic
    from langchain_google_genai import ChatGoogleGenerativeAI
    from langchain_core.messages import HumanMessage

    base_url = "http://localhost:8080/langchain"

    # OpenAI models via Langchain
    openai_llm = ChatOpenAI(
        model="gpt-4o-mini",
        openai_api_base=base_url
    )

    # Anthropic models via Langchain
    anthropic_llm = ChatAnthropic(
        model="claude-3-sonnet-20240229",
        anthropic_api_url=base_url
    )

    # Google models via Langchain
    google_llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        google_api_base=base_url
    )

    # All work the same way
    openai_response = openai_llm.invoke([HumanMessage(content="Hello GPT!")])
    anthropic_response = anthropic_llm.invoke([HumanMessage(content="Hello Claude!")])
    google_response = google_llm.invoke([HumanMessage(content="Hello Gemini!")])
    ```
  </Tab>

## Provider/Model Usage Examples (cont. 1)

  <Tab title="JavaScript">
    ```javascript theme={null}
    import { ChatOpenAI } from "@langchain/openai";
    import { ChatAnthropic } from "@langchain/anthropic";
    import { ChatGoogleGenerativeAI } from "@langchain/google-genai";

    const baseURL = "http://localhost:8080/langchain";

    // OpenAI models via Langchain
    const openaiLlm = new ChatOpenAI({
      model: "gpt-4o-mini",
      configuration: { baseURL }
    });

    // Anthropic models via Langchain
    const anthropicLlm = new ChatAnthropic({
      model: "claude-3-sonnet-20240229",
      clientOptions: { baseURL }
    });

    // Google models via Langchain
    const googleLlm = new ChatGoogleGenerativeAI({
      model: "gemini-1.5-flash",
      baseURL
    });

    // All work the same way
    const openaiResponse = await openaiLlm.invoke("Hello GPT!");
    const anthropicResponse = await anthropicLlm.invoke("Hello Claude!");
    const googleResponse = await googleLlm.invoke("Hello Gemini!");
    ```
  </Tab>
</Tabs>

***
