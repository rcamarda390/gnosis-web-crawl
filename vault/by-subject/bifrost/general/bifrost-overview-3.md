---
title: "Bifrost AI Gateway: SDK integrations"
category: general
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Bifrost AI Gateway: SDK integrations."
relates_to: ["bifrost-overview", "bifrost-overview-2", "bifrost-overview-4"]
---

# Bifrost AI Gateway

> Source: https://docs.getbifrost.ai/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Bifrost AI Gateway: SDK integrations.

## SDK integrations

Use Bifrost as a drop-in replacement for popular AI SDKs with zero code changes - just update the base URL.

<CardGroup cols={2}>
  <Card title="OpenAI SDK" icon="openai" href="/integrations/openai-sdk/overview">
    Drop-in replacement for the OpenAI Python and Node.js SDKs.
  </Card>

  <Card title="Anthropic SDK" icon="asterisk" href="/integrations/anthropic-sdk/overview">
    Drop-in replacement for the Anthropic Python and TypeScript SDKs.
  </Card>

  <Card title="Bedrock SDK" icon="aws" href="/integrations/bedrock-sdk/overview">
    Native AWS Bedrock SDK integration with full model support.
  </Card>

  <Card title="GenAI SDK" icon="diamond" href="/integrations/genai-sdk/overview">
    Drop-in replacement for the Google GenAI SDK.
  </Card>

  <Card title="LiteLLM" icon="train" href="/integrations/litellm-sdk">
    Compatibility with LiteLLM proxy and SDK for unified model access.
  </Card>

  <Card title="LangChain" icon="link" href="/integrations/langchain-sdk">
    Integration with the LangChain framework for building AI applications.
  </Card>

  <Card title="PydanticAI" icon="robot" href="/integrations/pydanticai-sdk">
    Integration with PydanticAI for type-safe AI agent development.
  </Card>
</CardGroup>

***

## Supported providers

Bifrost supports 20+ AI providers through a single unified API. Configure multiple providers and Bifrost handles routing, failover, and load balancing automatically. See the [full provider support matrix](/providers/supported-providers/overview) for detailed capability comparisons.

<CardGroup cols={3}>
  <Card title="OpenAI" icon="openai" href="/providers/supported-providers/openai">
    GPT-4o, o1, GPT-4, and more with full feature support.
  </Card>

  <Card title="Anthropic" icon="asterisk" href="/providers/supported-providers/anthropic">
    Claude 4, Claude 3.5, and Claude 3 model family.
  </Card>

  <Card title="AWS Bedrock" icon="aws" href="/providers/supported-providers/bedrock">
    Multi-model access with native AWS authentication.
  </Card>

  <Card title="Google Vertex AI" icon="v" href="/providers/supported-providers/vertex">
    Gemini and PaLM models with OAuth2 authentication.
  </Card>

  <Card title="Azure OpenAI" icon="microsoft" href="/providers/supported-providers/azure">
    OpenAI models via Azure with deployment management.
  </Card>

  <Card title="Google Gemini" icon="diamond" href="/providers/supported-providers/gemini">
    Gemini models with vision, audio, and embeddings.
  </Card>

  <Card title="Groq" icon="bolt" href="/providers/supported-providers/groq">
    Ultra-fast inference with LPU hardware acceleration.
  </Card>

  <Card title="Mistral" icon="m" href="/providers/supported-providers/mistral">
    Mistral and Mixtral models with tool support.
  </Card>

  <Card title="Cohere" icon="c" href="/providers/supported-providers/cohere">
    Command models with chat, embeddings, and reasoning.
  </Card>

  <Card title="Cerebras" icon="c" href="/providers/supported-providers/cerebras">
    High-speed inference with full streaming support.
  </Card>

  <Card title="Databricks" icon="database" href="/providers/supported-providers/databricks">
    Model Serving and Unity AI Gateway with PAT or OAuth M2M auth.
  </Card>
