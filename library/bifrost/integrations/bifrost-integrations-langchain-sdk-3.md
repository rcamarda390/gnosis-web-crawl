---
title: "Langchain SDK: Adding Custom Headers (cont. 3)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/langchain-sdk.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Langchain SDK: Adding Custom Headers (cont. 3)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-langchain-sdk.md
  - by-subject/bifrost/integrations/bifrost-integrations-langchain-sdk-2.md
  - by-subject/bifrost/integrations/bifrost-integrations-langchain-sdk-4.md
---

# Langchain SDK

> Source: https://docs.getbifrost.ai/integrations/langchain-sdk.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Langchain SDK: Adding Custom Headers (cont. 3).

## Adding Custom Headers (cont. 3)

> [tab] JavaScript
>
> ### ChatOpenAI
>
> Use defaultHeaders in configuration for OpenAI models:
>
> ```javascript theme={null}
> import { ChatOpenAI } from "@langchain/openai";
>
> const llm = new ChatOpenAI({
>   model: "gpt-4o-mini",
>   configuration: {
>     baseURL: "http://localhost:8080/langchain",
>     defaultHeaders: {
>       "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>",  // Replace with your actual Bifrost virtual key.
>     }
>   }
> });
>
> const response = await llm.invoke("Hello!");
> console.log(response.content);
> ```
>
> ### ChatAnthropic
>
> Use defaultHeaders in clientOptions for Anthropic models:
>
> ```javascript theme={null}
> import { ChatAnthropic } from "@langchain/anthropic";
>
> const llm = new ChatAnthropic({
>   model: "claude-3-sonnet-20240229",
>   clientOptions: {
>     baseURL: "http://localhost:8080/langchain",
>     defaultHeaders: {
>       "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>",  // Replace with your actual Bifrost virtual key.
>     }
>   }
> });
>
> const response = await llm.invoke("Hello!");
> console.log(response.content);
> ```
>
> ### ChatGoogleGenerativeAI
>
> Use additionalHeaders for Google/Gemini models:
>
> ```javascript theme={null}
> import { ChatGoogleGenerativeAI } from "@langchain/google-genai";
>
> const llm = new ChatGoogleGenerativeAI({
>   model: "gemini-2.5-flash",
>   baseURL: "http://localhost:8080/langchain",
>   additionalHeaders: {
>     "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>",  // Replace with your actual Bifrost virtual key.
>   }
> });
>
> const response = await llm.invoke("Hello!");
> console.log(response.content);
> ```

## Reasoning/Thinking Models

Control extended reasoning capabilities for models that support thinking/reasoning modes.

## Azure OpenAI Models

For Azure OpenAI reasoning models, use ChatOpenAI with the reasoning parameter and Azure-specific headers:

> [tab] Python
>
> ```python theme={null}
> from langchain_openai import ChatOpenAI
> from langchain_core.messages import HumanMessage
>
> # Azure OpenAI with reasoning control
> llm = ChatOpenAI(
>     model="azure/gpt-5.1",  # Azure deployment name
>     base_url="http://localhost:8080/langchain",
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
>     reasoning={
>         "effort": "high",      # "minimal" | "low" | "medium" | "high"
>         "summary": "detailed"  # "auto" | "concise" | "detailed"
>     },
>     default_headers={
>         "authorization": "Bearer your-azure-api-key",
>         "x-bf-azure-endpoint": "https://your-resource.openai.azure.com"
>     }
> )
>
> response = llm.invoke([HumanMessage(content="Solve this complex problem...")])
> ```

> [tab] JavaScript
>
> ```javascript theme={null}
> import { ChatOpenAI } from "@langchain/openai";
>
> // Azure OpenAI with reasoning control
> const llm = new ChatOpenAI({
>   model: "azure/gpt-5.1",  // Azure deployment name
>   configuration: {
>     baseURL: "http://localhost:8080/langchain",
>     defaultHeaders: {
>       "authorization": "Bearer your-azure-api-key",
>       "x-bf-azure-endpoint": "https://your-resource.openai.azure.com"
>     }
>   },
>   openAIApiKey: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
>   reasoning: {
>     effort: "high",
>     summary: "detailed"
>   }
> });
>
> const response = await llm.invoke("Solve this complex problem...");
> ```
