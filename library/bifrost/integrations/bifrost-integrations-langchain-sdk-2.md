---
title: "Langchain SDK: Adding Custom Headers (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/langchain-sdk.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Langchain SDK: Adding Custom Headers (cont. 1)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-langchain-sdk.md
  - by-subject/bifrost/integrations/bifrost-integrations-langchain-sdk-3.md
---

# Langchain SDK

> Source: https://docs.getbifrost.ai/integrations/langchain-sdk.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Langchain SDK: Adding Custom Headers (cont. 1).

## Adding Custom Headers (cont. 1)

> [tab] Python
>
> ### ChatOpenAI
>
> Use default_headers parameter for OpenAI models:
>
> ```python theme={null}
> from langchain_openai import ChatOpenAI
> from langchain_core.messages import HumanMessage
>
> llm = ChatOpenAI(
>     model="gpt-4o-mini",
>     openai_api_base="http://localhost:8080/langchain",
>     default_headers={
>         "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>",
>     }
> )
>
> response = llm.invoke([HumanMessage(content="Hello!")])
> print(response.content)
> ```
>
> ### ChatAnthropic
>
> Use default_headers parameter for Anthropic models:
>
> ```python theme={null}
> from langchain_anthropic import ChatAnthropic
> from langchain_core.messages import HumanMessage
>
> llm = ChatAnthropic(
>     model="claude-3-sonnet-20240229",
>     anthropic_api_url="http://localhost:8080/langchain",
>     default_headers={
>         "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
>     }
> )
>
> response = llm.invoke([HumanMessage(content="Hello!")])
> print(response.content)
> ```
>
> ### ChatGoogleGenerativeAI
>
> Use additional_headers parameter for Google/Gemini models:
>
> ```python theme={null}
> from langchain_google_genai import ChatGoogleGenerativeAI
> from langchain_core.messages import HumanMessage
>
> llm = ChatGoogleGenerativeAI(
>     model="gemini-2.5-flash",
>     google_api_base="http://localhost:8080/langchain",
>     additional_headers={
>         "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
>     }
> )
>
> response = llm.invoke([HumanMessage(content="Hello!")])
> print(response.content)
> ```
>
> ### ChatBedrockConverse
>
> For Bedrock models, there are two approaches:
>
> Method 1: Using the client's event system (after initialization)
>
> ```python theme={null}
> from langchain_aws import ChatBedrockConverse
> from langchain_core.messages import HumanMessage
>
> llm = ChatBedrockConverse(
>     model="us.anthropic.claude-haiku-4-5-20251001-v1:0",

## Adding Custom Headers (cont. 2)

>     region_name="us-west-2",
>     endpoint_url="http://localhost:8080/langchain",
>     aws_access_key_id="dummy-access-key",
>     aws_secret_access_key="dummy-secret-key",
>     max_tokens=2000
> )
>
> def add_bifrost_headers(request, kwargs):
>     """Add custom headers to Bedrock requests"""
>     request.headers.add_header("x-bf-vk", "<YOUR-BIFROST-VIRTUAL-KEY>")  # Replace with your actual Bifrost virtual key.
>
> # Register header injection for all Bedrock operations
> llm.client.meta.events.register_first(
>     "before-sign.bedrock-runtime.*",
>     add_bifrost_headers
> )
>
> response = llm.invoke([HumanMessage(content="Hello!")])
> print(response.content)
> ```
>
> Method 2: Pre-configuring a boto3 client**
>
> ```python theme={null}
> from langchain_aws import ChatBedrockConverse
> from langchain_core.messages import HumanMessage
> import boto3
>
> # Create and configure boto3 client
> bedrock_client = boto3.client(
>     service_name="bedrock-runtime",
>     region_name="us-west-2",
>     endpoint_url="http://localhost:8080/langchain",
>     aws_access_key_id="dummy-access-key",
>     aws_secret_access_key="dummy-secret-key"
> )
>
> def add_bifrost_headers(request, **kwargs):
>     """Add custom headers to Bedrock requests"""
>     request.headers.add_header("x-bf-vk", "<YOUR-BIFROST-VIRTUAL-KEY>")  # Replace with your actual Bifrost virtual key.
>
> # Register header injection before creating LLM
> bedrock_client.meta.events.register_first(
>     "before-sign.bedrock-runtime.*",
>     add_bifrost_headers
> )
>
> # Pass the configured client to ChatBedrockConverse
> llm = ChatBedrockConverse(
>     model="us.anthropic.claude-haiku-4-5-20251001-v1:0",
>     client=bedrock_client,
>     max_tokens=2000
> )
>
> response = llm.invoke([HumanMessage(content="Hello!")])
> print(response.content)
> ```
