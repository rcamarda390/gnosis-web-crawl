---
title: "Integrations"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/integrations.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Integrations."
relates_to:
---

# Integrations

> Source: https://docs.getbifrost.ai/quickstart/gateway/integrations.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Integrations.

> Use Bifrost as a drop-in replacement for existing AI provider SDKs with zero code changes. Just change the base URL and unlock advanced features.

## What are Integrations?

Integrations are protocol adapters that make Bifrost 100% compatible with existing AI provider SDKs. They translate between provider-specific API formats (OpenAI, Anthropic, Google GenAI) and Bifrost's unified API, enabling you to:

* Drop-in replacement - Change only the base URL in your existing code
* Zero migration effort - Keep your current SDK and request/response handling
* Instant feature access - Get governance, caching, fallbacks, and monitoring without code changes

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

> [!NOTE]
>
> If Bifrost is served under a path prefix (server.base_path), include it in base_url, for example https://example.com/bifrost/openai. See [Serving under a path prefix](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-nginx-reverse-proxy.md).

That's it! Your application now has automatic fallbacks, governance, monitoring, and all Bifrost features.

## Available Integrations

Bifrost provides complete compatibility with these popular AI SDKs:

* [OpenAI SDK](https://docs.getbifrost.ai/integrations/openai-sdk)
* [Anthropic SDK](https://docs.getbifrost.ai/integrations/anthropic-sdk)
* [Google GenAI SDK](https://docs.getbifrost.ai/integrations/genai-sdk)
* [LiteLLM](by-subject/bifrost/integrations/bifrost-integrations-litellm-sdk.md)
* [LangChain](by-subject/bifrost/integrations/bifrost-integrations-langchain-sdk.md)
* [Passthrough Endpoints](by-subject/bifrost/integrations/bifrost-integrations-passthrough.md)

## Learn More

For detailed setup guides, compatibility information, and advanced usage:

➜ [Complete Integration Documentation](by-subject/bifrost/integrations/bifrost-integrations-what-is-an-integration.md)

## Next Steps

Now that you understand integrations, explore these related topics:

### Essential Topics

* [Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) - Set up multiple AI providers for redundancy
* [Tool Calling](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-tool-calling.md) - Enable AI models to use external functions
* [Streaming Responses](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-streaming.md) - Real-time response generation
* [Multimodal AI](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal.md) - Process images, audio, and multimedia content

### Advanced Topics

* [Core Features](https://docs.getbifrost.ai/features/) - Governance, caching, and observability
* [Architecture](by-subject/bifrost/general/bifrost-architecture.md) - How Bifrost works internally
* [Deployment](https://docs.getbifrost.ai/deployment-guides) - Production setup and scaling
