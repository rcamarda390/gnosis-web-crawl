---
title: "Overview"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/cohere-sdk/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-cohere-sdk-overview-2.md
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/cohere-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview.

> Use Bifrost as a drop-in replacement for the Cohere API with full compatibility and enhanced features.

## Overview

Bifrost provides Cohere v2 API compatibility through protocol adaptation. The integration accepts Cohere's native request bodies on /cohere, converts them into Bifrost's internal format, and rebuilds Cohere's native response envelopes on the way out. Point the official Cohere SDK at Bifrost and your existing code keeps working, with governance, load balancing, semantic caching, logging and multi-provider routing added underneath.

Endpoint: /cohere

### Supported routes

| Route | Cohere SDK method | Bifrost operation | Streaming |
| - | - | - | - |
| POST /cohere/v2/chat | chat() / chat_stream() | Chat completion | ✅ |
| POST /cohere/v2/embed | embed() | Embedding, including text + image inputs | - |
| POST /cohere/v2/rerank | rerank() | Rerank | - |
| POST /cohere/v1/tokenize | tokenize() | Count tokens | - |

Each route works against Cohere models by default and against any other provider when the model is prefixed with the provider name (see Provider/Model Usage).

> [!NOTE]
>
> The Cohere SDKs append the version path themselves (/v2/chat, /v2/embed, /v2/rerank, /v1/tokenize), so the base URL is the bare http://localhost:8080/cohere, without a version suffix.

## Setup

> [tab] Python
>
> ```python {5} theme={null}
> import cohere
>
> # Configure client to use Bifrost
> co = cohere.ClientV2(
>     base_url="http://localhost:8080/cohere",
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
> )
>
> # Make requests as usual
> response = co.chat(
>     model="command-a-03-2025",
>     messages=[{"role": "user", "content": "Hello!"}],
> )
>
> print(response.message.content[0].text)
> ```

> [tab] JavaScript
>
> ```javascript {5} theme={null}
> import { CohereClientV2 } from "cohere-ai";
>
> // Configure client to use Bifrost
> const cohere = new CohereClientV2({
>   baseUrl: "http://localhost:8080/cohere",
>   token: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
> });
>
> // Make requests as usual
> const response = await cohere.chat({
>   model: "command-a-03-2025",
>   messages: [{ role: "user", content: "Hello!" }],
> });
>
> console.log(response.message.content[0].text);
> ```

## Provider/Model Usage Examples

Use multiple providers through the same Cohere SDK format by prefixing model names with the provider. Bifrost converts the Cohere request into the target provider's format and converts the result back into Cohere's response shape.

> [tab] Python
>
> ```python theme={null}
> import cohere
>
> co = cohere.ClientV2(
>     base_url="http://localhost:8080/cohere",
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
> )
>
> # Cohere models (default)
> cohere_response = co.chat(
>     model="command-a-03-2025",
>     messages=[{"role": "user", "content": "Hello from Cohere!"}],
> )
>
> # OpenAI models via Cohere SDK format
> openai_response = co.chat(
>     model="openai/gpt-4o-mini",
>     messages=[{"role": "user", "content": "Hello from OpenAI!"}],
> )
>
> # Anthropic models
> anthropic_response = co.chat(
>     model="anthropic/claude-sonnet-4-20250514",
>     messages=[{"role": "user", "content": "Hello from Claude!"}],
> )
>
> # Bedrock models
> bedrock_response = co.chat(
>     model="bedrock/anthropic.claude-3-5-sonnet-20241022-v2:0",
>     messages=[{"role": "user", "content": "Hello from Bedrock!"}],
> )
>
> # OpenAI embeddings via Cohere SDK format
> openai_embeddings = co.embed(
>     model="openai/text-embedding-3-small",
>     texts=["hello"],
>     input_type="search_document",
>     embedding_types=["float"],
> )
> ```
