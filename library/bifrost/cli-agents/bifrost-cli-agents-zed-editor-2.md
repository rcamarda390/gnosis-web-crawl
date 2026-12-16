---
title: "Zed Editor: Using Multiple Providers"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/zed-editor.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Zed Editor: Using Multiple Providers."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-zed-editor.md
---

# Zed Editor

> Source: https://docs.getbifrost.ai/cli-agents/zed-editor.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Zed Editor: Using Multiple Providers.

## Using Multiple Providers

Bifrost routes requests to the correct provider based on the model name. Use the provider/model-name format to access any configured provider through the single OpenAI-compatible endpoint:

```
anthropic/claude-sonnet-4-5-20250929
openai/gpt-5
gemini/gemini-2.5-pro
mistral/mistral-large-latest
```

### Supported Providers

Bifrost supports the following providers with the provider/model-name format:

openai, azure, gemini, vertex, bedrock, mistral, groq, cerebras, deepseek, cohere, perplexity, xai, ollama, openrouter, huggingface, nebius, parasail, replicate, vllm, sgl

> [!WARNING]
>
> Non-native models must support tool use for Zed's AI features (code actions, refactoring) to work properly. Models without tool use support will only work for basic chat and completions.

> [!NOTE]
>
> Zed connects to Bifrost via a single OpenAI-compatible endpoint. Bifrost handles routing to the correct provider based on the model name - no per-provider configuration needed.

## Observability

All Zed requests through Bifrost are logged. Monitor them at http://localhost:8080/logs - filter by provider, model, or search through conversation content to track usage.

## Next Steps

* [Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) - Configure AI providers in Bifrost
* [Virtual Keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) - Set up usage limits and access control
