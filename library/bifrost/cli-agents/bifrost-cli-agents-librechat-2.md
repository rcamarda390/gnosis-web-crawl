---
title: "LibreChat: Model Selection"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/librechat.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use LibreChat: Model Selection."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-librechat.md
---

# LibreChat

> Source: https://docs.getbifrost.ai/cli-agents/librechat.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use LibreChat: Model Selection.

## Model Selection

LibreChat displays models from the models.default list or fetches them from Bifrost when models.fetch is enabled. Use Bifrost model IDs in provider/model format to access any configured provider:

```yaml theme={null}
models:
  default:
    - "openai/gpt-5"
    - "anthropic/claude-sonnet-4-5-20250929"
    - "gemini/gemini-2.5-pro"
    - "groq/llama-3.3-70b-versatile"
  fetch: true
```

* Use powerful models like openai/gpt-5 or anthropic/claude-sonnet-4-5-20250929 for complex conversations
* Use fast models like groq/llama-3.3-70b-versatile for quick responses
* Set titleModel and summaryModel to lighter models to reduce cost for metadata generation

## Using Multiple Providers

Bifrost routes requests to the correct provider based on the model name. Use the provider/model-name format to access any configured provider through the single /v1 endpoint:

```
anthropic/claude-sonnet-4-5-20250929
openai/gpt-5
gemini/gemini-2.5-pro
mistral/mistral-large-latest
```

### Supported Providers

Bifrost supports the following providers with the provider/model-name format:

openai, azure, gemini, vertex, bedrock, mistral, groq, cerebras, deepseek, cohere, perplexity, xai, ollama, openrouter, huggingface, nebius, parasail, replicate, vllm, sgl

> [!NOTE]
>
> LibreChat connects to Bifrost via a single OpenAI-compatible endpoint. Bifrost handles routing to the correct provider based on the model name - no per-provider configuration needed in LibreChat.

## Observability

All LibreChat traffic through Bifrost is logged. Monitor it at http://localhost:8080/logs - filter by provider, model, or search through conversation content to track usage across your team.

## Next Steps

* [Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) - Configure AI providers in Bifrost
* [Virtual Keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) - Set up usage limits and access control
