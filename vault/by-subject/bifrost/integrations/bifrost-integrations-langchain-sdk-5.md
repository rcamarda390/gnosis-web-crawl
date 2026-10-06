---
title: "Langchain SDK: Bedrock Models (Anthropic & Nova)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/langchain-sdk.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Langchain SDK: Bedrock Models (Anthropic & Nova)."
relates_to: ["bifrost-integrations-langchain-sdk", "bifrost-integrations-langchain-sdk-4", "bifrost-integrations-langchain-sdk-6"]
---

# Langchain SDK

> Source: https://docs.getbifrost.ai/integrations/langchain-sdk.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Langchain SDK: Bedrock Models (Anthropic & Nova).

## Bedrock Models (Anthropic & Nova)

Both Anthropic Claude and Amazon Nova models support reasoning/thinking capabilities via Bedrock. Use `ChatBedrockConverse` with model-specific configuration formats.

<Tabs group="langchain-sdk">
  <Tab title="Python">
    #### Anthropic Claude Models

    ```python theme={null}
    from langchain_aws import ChatBedrockConverse
    from langchain_core.messages import HumanMessage

    # Bedrock Claude with reasoning control
    llm = ChatBedrockConverse(
        model="us.anthropic.claude-opus-4-5-20251101-v1:0",
        region_name="<YOUR-AWS-REGION>",
        endpoint_url="http://localhost:8080/langchain",
        aws_access_key_id="dummy-access-key",
        aws_secret_access_key="dummy-secret-key",
        max_tokens=2000,
        additional_model_request_fields={  # Anthropic format
            "reasoning_config": {
                "type": "enabled",
                "budget_tokens": 1500,  # Control thinking token budget
            }
        }
    )

    response = llm.invoke([HumanMessage(content="Reason through this problem...")])
    ```

    #### Amazon Nova Models

    ```python theme={null}
    from langchain_aws import ChatBedrockConverse
    from langchain_core.messages import HumanMessage

    # Bedrock Nova with reasoning control
    llm = ChatBedrockConverse(
        model="global.amazon.nova-2-lite-v1:0",
        region_name="dummy-region",
        endpoint_url="http://localhost:8080/langchain",
        aws_access_key_id="dummy-access-key",
        aws_secret_access_key="dummy-secret-key",
        max_tokens=2000,
        additional_model_request_fields={  # Nova format
            "reasoningConfig": {
                "type": "enabled",
                "maxReasoningEffort": "high",  # "low" | "medium" | "high"
            }
        }
    )

    response = llm.invoke([HumanMessage(content="Reason through this problem...")])
    ```
  </Tab>
</Tabs>

<Note>
  **Model-Specific Configuration:**

## Bedrock Models (Anthropic & Nova) (cont. 1)

  * **Anthropic Claude models** use `reasoning_config` (snake\_case) with `budget_tokens` to control the token budget for reasoning
  * **Amazon Nova models** use `reasoningConfig` (camelCase) with `maxReasoningEffort` to control reasoning intensity ("low", "medium", "high")
</Note>

## Google/Vertex AI Models

For Google Gemini 2.5 models (Pro, Flash) and Gemini 3, use `ChatGoogleGenerativeAI` with the `thinking_budget` parameter:

<Tabs group="langchain-sdk">
  <Tab title="Python">
    ```python theme={null}
    from langchain_google_genai import ChatGoogleGenerativeAI
    from langchain_core.messages import HumanMessage

    # Gemini with thinking budget control
    llm = ChatGoogleGenerativeAI(
        model="gemini/gemini-2.5-flash",  # or "vertex/gemini-2.5-flash"
        base_url="http://localhost:8080/langchain",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        max_tokens=4000,
        thinking_budget=1024,    # 0=disable, -1=dynamic, >0=constrained token budget
        include_thoughts=True,   # Include reasoning in response
    )

    response = llm.invoke([HumanMessage(content="Reason through this problem...")])
    ```
  </Tab>
</Tabs>

<Warning>
  **Experimental Module:** `ChatGoogleGenerativeAI` is a recently released module that deprecates `ChatVertexAI`. It may have some issues or breaking changes. If you encounter problems, you can use `ChatAnthropic` with `model="gemini/..."` or `model="vertex/..."` as an alternative, which provides stable access to Gemini and Vertex AI models through Bifrost.
</Warning>

***
