---
title: "Langchain SDK: Azure OpenAI Models"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/langchain-sdk.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Langchain SDK: Azure OpenAI Models."
relates_to: ["bifrost-integrations-langchain-sdk", "bifrost-integrations-langchain-sdk-3", "bifrost-integrations-langchain-sdk-5"]
---

# Langchain SDK

> Source: https://docs.getbifrost.ai/integrations/langchain-sdk.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Langchain SDK: Azure OpenAI Models.

## Azure OpenAI Models

For Azure OpenAI reasoning models, use `ChatOpenAI` with the `reasoning` parameter and Azure-specific headers:

<Tabs group="langchain-sdk">
  <Tab title="Python">
    ```python theme={null}
    from langchain_openai import ChatOpenAI
    from langchain_core.messages import HumanMessage

    # Azure OpenAI with reasoning control
    llm = ChatOpenAI(
        model="azure/gpt-5.1",  # Azure deployment name
        base_url="http://localhost:8080/langchain",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        reasoning={
            "effort": "high",      # "minimal" | "low" | "medium" | "high"
            "summary": "detailed"  # "auto" | "concise" | "detailed"
        },
        default_headers={
            "authorization": "Bearer your-azure-api-key",
            "x-bf-azure-endpoint": "https://your-resource.openai.azure.com"
        }
    )

    response = llm.invoke([HumanMessage(content="Solve this complex problem...")])
    ```
  </Tab>

  <Tab title="JavaScript">
    ```javascript theme={null}
    import { ChatOpenAI } from "@langchain/openai";

    // Azure OpenAI with reasoning control
    const llm = new ChatOpenAI({
      model: "azure/gpt-5.1",  // Azure deployment name
      configuration: {
        baseURL: "http://localhost:8080/langchain",
        defaultHeaders: {
          "authorization": "Bearer your-azure-api-key",
          "x-bf-azure-endpoint": "https://your-resource.openai.azure.com"
        }
      },
      openAIApiKey: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
      reasoning: {
        effort: "high",
        summary: "detailed"
      }
    });

    const response = await llm.invoke("Solve this complex problem...");
    ```
  </Tab>
</Tabs>

## OpenAI Models

For OpenAI reasoning models, use `ChatOpenAI` with the `reasoning` parameter:

<Tabs group="langchain-sdk">
  <Tab title="Python">
    ```python theme={null}
    from langchain_openai import ChatOpenAI
    from langchain_core.messages import HumanMessage

    # OpenAI with reasoning control
    llm = ChatOpenAI(
        model="gpt-5",
        base_url="http://localhost:8080/langchain",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        max_tokens=2000,
        reasoning={
            "effort": "high",
            "summary": "detailed"
        }
    )

    response = llm.invoke([HumanMessage(content="Solve this complex problem...")])
    ```
  </Tab>

  <Tab title="JavaScript">
    ```javascript theme={null}
    import { ChatOpenAI } from "@langchain/openai";

    const llm = new ChatOpenAI({
      model: "gpt-5",
      configuration: {
        baseURL: "http://localhost:8080/langchain"
      },
      openAIApiKey: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
      reasoning: {
        effort: "high",
        summary: "detailed"
      }
    });

    const response = await llm.invoke("Solve this complex problem...");
    ```
  </Tab>
</Tabs>
