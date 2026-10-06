---
title: "Langchain SDK: Adding Custom Headers (cont. 2)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/langchain-sdk.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Langchain SDK: Adding Custom Headers (cont. 2)."
relates_to: ["bifrost-integrations-langchain-sdk", "bifrost-integrations-langchain-sdk-2", "bifrost-integrations-langchain-sdk-4"]
---

# Langchain SDK

> Source: https://docs.getbifrost.ai/integrations/langchain-sdk.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Langchain SDK: Adding Custom Headers (cont. 2).

## Adding Custom Headers (cont. 2)

    ```python theme={null}
    from langchain_aws import ChatBedrockConverse
    from langchain_core.messages import HumanMessage
    import boto3

    # Create and configure boto3 client
    bedrock_client = boto3.client(
        service_name="bedrock-runtime",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/langchain",
        aws_access_key_id="dummy-access-key",
        aws_secret_access_key="dummy-secret-key"
    )

    def add_bifrost_headers(request, **kwargs):
        """Add custom headers to Bedrock requests"""
        request.headers.add_header("x-bf-vk", "<YOUR-BIFROST-VIRTUAL-KEY>")  # Replace with your actual Bifrost virtual key.

    # Register header injection before creating LLM
    bedrock_client.meta.events.register_first(
        "before-sign.bedrock-runtime.*",
        add_bifrost_headers
    )

    # Pass the configured client to ChatBedrockConverse
    llm = ChatBedrockConverse(
        model="us.anthropic.claude-haiku-4-5-20251001-v1:0",
        client=bedrock_client,
        max_tokens=2000
    )

    response = llm.invoke([HumanMessage(content="Hello!")])
    print(response.content)
    ```
  </Tab>

  <Tab title="JavaScript">
    ### ChatOpenAI

    Use `defaultHeaders` in configuration for OpenAI models:

    ```javascript theme={null}
    import { ChatOpenAI } from "@langchain/openai";

    const llm = new ChatOpenAI({
      model: "gpt-4o-mini",
      configuration: {
        baseURL: "http://localhost:8080/langchain",
        defaultHeaders: {
          "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>",  // Replace with your actual Bifrost virtual key.
        }
      }
    });

    const response = await llm.invoke("Hello!");
    console.log(response.content);
    ```

    ### ChatAnthropic

    Use `defaultHeaders` in clientOptions for Anthropic models:

## Adding Custom Headers (cont. 3)

    ```javascript theme={null}
    import { ChatAnthropic } from "@langchain/anthropic";

    const llm = new ChatAnthropic({
      model: "claude-3-sonnet-20240229",
      clientOptions: {
        baseURL: "http://localhost:8080/langchain",
        defaultHeaders: {
          "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>",  // Replace with your actual Bifrost virtual key.
        }
      }
    });

    const response = await llm.invoke("Hello!");
    console.log(response.content);
    ```

    ### ChatGoogleGenerativeAI

    Use `additionalHeaders` for Google/Gemini models:

    ```javascript theme={null}
    import { ChatGoogleGenerativeAI } from "@langchain/google-genai";

    const llm = new ChatGoogleGenerativeAI({
      model: "gemini-2.5-flash",
      baseURL: "http://localhost:8080/langchain",
      additionalHeaders: {
        "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>",  // Replace with your actual Bifrost virtual key.
      }
    });

    const response = await llm.invoke("Hello!");
    console.log(response.content);
    ```
  </Tab>
</Tabs>

***

## Reasoning/Thinking Models

Control extended reasoning capabilities for models that support thinking/reasoning modes.
