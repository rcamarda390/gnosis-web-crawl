---
title: "Langchain SDK: OpenAI Models"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/langchain-sdk.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Langchain SDK: OpenAI Models."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-langchain-sdk.md
  - by-subject/bifrost/integrations/bifrost-integrations-langchain-sdk-3.md
  - by-subject/bifrost/integrations/bifrost-integrations-langchain-sdk-5.md
---

# Langchain SDK

> Source: https://docs.getbifrost.ai/integrations/langchain-sdk.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Langchain SDK: OpenAI Models.

## OpenAI Models

For OpenAI reasoning models, use ChatOpenAI with the reasoning parameter:

> [tab] Python
>
> ```python theme={null}
> from langchain_openai import ChatOpenAI
> from langchain_core.messages import HumanMessage
>
> # OpenAI with reasoning control
> llm = ChatOpenAI(
>     model="gpt-5",
>     base_url="http://localhost:8080/langchain",
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
>     max_tokens=2000,
>     reasoning={
>         "effort": "high",
>         "summary": "detailed"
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
> const llm = new ChatOpenAI({
>   model: "gpt-5",
>   configuration: {
>     baseURL: "http://localhost:8080/langchain"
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

## Bedrock Models (Anthropic & Nova)

Both Anthropic Claude and Amazon Nova models support reasoning/thinking capabilities via Bedrock. Use ChatBedrockConverse with model-specific configuration formats.

> [tab] Python
>
> #### Anthropic Claude Models
>
> ```python theme={null}
> from langchain_aws import ChatBedrockConverse
> from langchain_core.messages import HumanMessage
>
> # Bedrock Claude with reasoning control
> llm = ChatBedrockConverse(
>     model="us.anthropic.claude-opus-4-5-20251101-v1:0",
>     region_name="<YOUR-AWS-REGION>",
>     endpoint_url="http://localhost:8080/langchain",
>     aws_access_key_id="dummy-access-key",
>     aws_secret_access_key="dummy-secret-key",
>     max_tokens=2000,
>     additional_model_request_fields={  # Anthropic format
>         "reasoning_config": {
>             "type": "enabled",
>             "budget_tokens": 1500,  # Control thinking token budget
>         }
>     }
> )
>
> response = llm.invoke([HumanMessage(content="Reason through this problem...")])
> ```
>
> #### Amazon Nova Models
>
> ```python theme={null}
> from langchain_aws import ChatBedrockConverse
> from langchain_core.messages import HumanMessage
>
> # Bedrock Nova with reasoning control
> llm = ChatBedrockConverse(
>     model="global.amazon.nova-2-lite-v1:0",
>     region_name="dummy-region",
>     endpoint_url="http://localhost:8080/langchain",
>     aws_access_key_id="dummy-access-key",
>     aws_secret_access_key="dummy-secret-key",
>     max_tokens=2000,
>     additional_model_request_fields={  # Nova format
>         "reasoningConfig": {
>             "type": "enabled",
>             "maxReasoningEffort": "high",  # "low" | "medium" | "high"
>         }
>     }
> )
>
> response = llm.invoke([HumanMessage(content="Reason through this problem...")])
> ```

## Bedrock Models (Anthropic & Nova) (cont. 1)

> [!NOTE]
>
> Model-Specific Configuration:
>
> * Anthropic Claude models use reasoning_config (snake\_case) with budget_tokens to control the token budget for reasoning
> * Amazon Nova models use reasoningConfig (camelCase) with maxReasoningEffort to control reasoning intensity ("low", "medium", "high")
