---
title: "Drop-in Replacement"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/drop-in-replacement.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Drop-in Replacement."
relates_to:
---

# Drop-in Replacement

> Source: https://docs.getbifrost.ai/features/drop-in-replacement.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Drop-in Replacement.

> Replace your existing AI SDK connections with Bifrost by changing just the base URL. Keep your code, gain advanced features like fallbacks, load balancing, and governance.

## Zero Code Changes

The Bifrost Gateway acts as a drop-in replacement for popular AI SDKs. This means you can point your existing OpenAI, Anthropic, or Google GenAI client to Bifrost's HTTP gateway and instantly gain access to advanced features without rewriting your application.

The magic happens with a single line change: update your base_url to point to Bifrost's gateway, and everything else stays exactly the same.

## How It Works

Bifrost provides 100% compatible endpoints for popular AI SDKs by acting as a protocol adapter. Your existing SDK code continues to work unchanged, but now benefits from Bifrost's multi-provider support, automatic failovers, semantic caching, and governance features.

> [!NOTE]
>
> If Bifrost is served under a path prefix (server.base_path), include it in base_url, for example https://example.com/bifrost/openai. See [Serving under a path prefix](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-nginx-reverse-proxy.md).

> [tab] OpenAI SDK
>
> ```python theme={null}
> # Before: Direct to OpenAI
> client = openai.OpenAI(
>     api_key="<YOUR-OPENAI-API-KEY>"
> )
>
> # After: Through Bifrost
> client = openai.OpenAI(
>     base_url="http://localhost:8080/openai",  # Only change needed
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
> )
> ```

> [tab] Anthropic SDK
>
> ```python theme={null}
> # Before: Direct to Anthropic
> client = anthropic.Anthropic(
>     api_key="<YOUR-ANTHROPIC-API-KEY>"
> )
>
> # After: Through Bifrost
> client = anthropic.Anthropic(
>     base_url="http://localhost:8080/anthropic",  # Only change needed
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
> )
> ```

## Instant Advanced Features

Once your SDK points to Bifrost, you automatically get:

* Multi-provider support with automatic failovers
* Load balancing across multiple API keys
* Semantic caching for faster responses
* Governance controls for usage monitoring and budgets
* Request/response logging and analytics
* Rate limiting and circuit breakers

and so much more! All without changing a single line of your application logic.

## Complete Integration Support

Bifrost provides drop-in compatibility for multiple popular AI SDKs and frameworks:

* [OpenAI SDK](https://docs.getbifrost.ai/integrations/openai-sdk)
* [Anthropic SDK](https://docs.getbifrost.ai/integrations/anthropic-sdk)
* [Google GenAI SDK](https://docs.getbifrost.ai/integrations/genai-sdk)
* [LiteLLM](by-subject/bifrost/integrations/bifrost-integrations-litellm-sdk.md)
* [LangChain](by-subject/bifrost/integrations/bifrost-integrations-langchain-sdk.md)

For detailed setup instructions and compatibility information: [Complete Integration Guide](by-subject/bifrost/integrations/bifrost-integrations-what-is-an-integration.md)
