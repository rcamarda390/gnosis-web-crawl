---
title: "Qwen Code: Using Multiple Providers"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/qwen-code.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Qwen Code: Using Multiple Providers."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-qwen-code.md
---

# Qwen Code

> Source: https://docs.getbifrost.ai/cli-agents/qwen-code.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Qwen Code: Using Multiple Providers.

## Using Multiple Providers

Bifrost routes requests to the correct provider based on the model name. Use the provider/model-name format in your modelProviders config to access any configured provider through the single OpenAI endpoint:

```
anthropic/claude-sonnet-4-5-20250929
openai/gpt-5
gemini/gemini-2.5-pro
mistral/mistral-large-latest
```

Add multiple models to your modelProviders.openai array - they all use the same Bifrost baseUrl and envKey.

### Supported Providers

Bifrost supports the following providers with the provider/model-name format:

openai, azure, gemini, vertex, bedrock, mistral, groq, cerebras, deepseek, cohere, perplexity, xai, ollama, openrouter, huggingface, nebius, parasail, replicate, vllm, sgl

> [!WARNING]
>
> Non-native models must support tool use for Qwen Code to work properly. Qwen Code relies on tool calling for file operations, terminal commands, and code editing. Models without tool use support will fail on most operations.

> [!NOTE]
>
> Qwen Code connects to Bifrost via a single OpenAI-compatible endpoint. Bifrost handles routing to the correct provider based on the model name - no per-provider configuration needed.

## Observability

All Qwen Code traffic through Bifrost is logged. Monitor it at http://localhost:8080/logs - filter by provider, model, or search through conversation content to track usage.

## Next Steps

* [Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) - Configure AI providers in Bifrost
* [Virtual Keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) - Set up usage limits and access control
