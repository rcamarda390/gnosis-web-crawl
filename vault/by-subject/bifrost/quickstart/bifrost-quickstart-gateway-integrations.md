---
title: "Integrations"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/integrations.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Integrations."
relates_to: []
---

# Integrations

> Source: https://docs.getbifrost.ai/quickstart/gateway/integrations.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Integrations.

> Use Bifrost as a drop-in replacement for existing AI provider SDKs with zero code changes. Just change the base URL and unlock advanced features.

## What are Integrations?

Integrations are protocol adapters that make Bifrost **100% compatible** with existing AI provider SDKs. They translate between provider-specific API formats (OpenAI, Anthropic, Google GenAI) and Bifrost's unified API, enabling you to:

* **Drop-in replacement** - Change only the base URL in your existing code
* **Zero migration effort** - Keep your current SDK and request/response handling
* **Instant feature access** - Get governance, caching, fallbacks, and monitoring without code changes

## Quick Example

### Before (Direct Provider)

```python theme={null}
import openai

client = openai.OpenAI(
    api_key="<YOUR-OPENAI-API-KEY>"
)
```

### After (Bifrost Integration)

```python theme={null}
import openai

client = openai.OpenAI(
    base_url="http://localhost:8080/openai",  # Point to Bifrost
    api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
)
```

**That's it!** Your application now has automatic fallbacks, governance, monitoring, and all Bifrost features.

## Available Integrations

Bifrost provides complete compatibility with these popular AI SDKs:

* **[OpenAI SDK](../../integrations/openai-sdk)**
* **[Anthropic SDK](../../integrations/anthropic-sdk)**
* **[Google GenAI SDK](../../integrations/genai-sdk)**
* **[LiteLLM](../../integrations/litellm-sdk)**
* **[LangChain](../../integrations/langchain-sdk)**
* **[Passthrough Endpoints](../../integrations/passthrough)**

## Learn More

For detailed setup guides, compatibility information, and advanced usage:

**➜ [Complete Integration Documentation](../../integrations/what-is-an-integration)**

## Next Steps

Now that you understand integrations, explore these related topics:

### Essential Topics

* **[Provider Configuration](./provider-configuration)** - Set up multiple AI providers for redundancy
* **[Tool Calling](./tool-calling)** - Enable AI models to use external functions
* **[Streaming Responses](./streaming)** - Real-time response generation
* **[Multimodal AI](./multimodal)** - Process images, audio, and multimedia content

### Advanced Topics

* **[Core Features](../../features/)** - Governance, caching, and observability
* **[Architecture](../../architecture/)** - How Bifrost works internally
* **[Deployment](../../deployment-guides)** - Production setup and scaling

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
