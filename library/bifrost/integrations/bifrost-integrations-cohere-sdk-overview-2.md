---
title: "Overview: Provider/Model Usage Examples (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/cohere-sdk/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview: Provider/Model Usage Examples (cont. 1)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-cohere-sdk-overview.md
  - by-subject/bifrost/integrations/bifrost-integrations-cohere-sdk-overview-3.md
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/cohere-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview: Provider/Model Usage Examples (cont. 1).

## Provider/Model Usage Examples (cont. 1)

> [tab] JavaScript
>
> ```javascript theme={null}
> import { CohereClientV2 } from "cohere-ai";
>
> const cohere = new CohereClientV2({
>   baseUrl: "http://localhost:8080/cohere",
>   token: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
> });
>
> // Cohere models (default)
> const cohereResponse = await cohere.chat({
>   model: "command-a-03-2025",
>   messages: [{ role: "user", content: "Hello from Cohere!" }],
> });
>
> // OpenAI models via Cohere SDK format
> const openaiResponse = await cohere.chat({
>   model: "openai/gpt-4o-mini",
>   messages: [{ role: "user", content: "Hello from OpenAI!" }],
> });
>
> // Anthropic models
> const anthropicResponse = await cohere.chat({
>   model: "anthropic/claude-sonnet-4-20250514",
>   messages: [{ role: "user", content: "Hello from Claude!" }],
> });
>
> // OpenAI embeddings via Cohere SDK format
> const openaiEmbeddings = await cohere.embed({
>   model: "openai/text-embedding-3-small",
>   texts: ["hello"],
>   inputType: "search_document",
>   embeddingTypes: ["float"],
> });
> ```

## Chat

/cohere/v2/chat accepts the full Cohere v2 chat body: messages, tools, response_format, thinking, max_tokens, temperature, p, k, stop_sequences and the rest. Bifrost maps these onto each provider's own parameters. See the [Cohere provider page](by-subject/bifrost/providers/bifrost-providers-supported-providers-cohere.md) for the exact parameter mapping.

## Streaming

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
> for event in co.chat_stream(
>     model="command-a-03-2025",
>     messages=[{"role": "user", "content": "Write a haiku about gateways."}],
> ):
>     if event.type == "content-delta":
>         print(event.delta.message.content.text, end="", flush=True)
> ```

> [tab] JavaScript
>
> ```javascript theme={null}
> import { CohereClientV2 } from "cohere-ai";
>
> const cohere = new CohereClientV2({
>   baseUrl: "http://localhost:8080/cohere",
>   token: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
> });
>
> const stream = await cohere.chatStream({
>   model: "command-a-03-2025",
>   messages: [{ role: "user", content: "Write a haiku about gateways." }],
> });
>
> for await (const event of stream) {
>   if (event.type === "content-delta") {
>     process.stdout.write(event.delta?.message?.content?.text ?? "");
>   }
> }
> ```

## Streaming (cont. 1)

> [!WARNING]
>
> Streaming on /cohere/v2/chat returns Cohere's native event stream only when both hold: the model is served by Cohere, and raw responses are enabled for the Cohere provider. Bifrost replays the raw Cohere events rather than rebuilding them, so without raw responses the stream is emitted in Bifrost's OpenAI-style chunk format even for Cohere models, and the Cohere SDK's stream parser will not understand it.
>
> Enable raw responses either in the provider config or per request:
>
> ```json theme={null}
> {
>   "providers": {
>     "cohere": {
>       "keys": [{ "name": "cohere-key", "value": "env.COHERE_API_KEY", "weight": 1.0 }],
>       "send_back_raw_response": true
>     }
>   }
> }
> ```
>
> ```
> x-bf-send-back-raw-response: true
> ```
>
> For a provider/model that routes elsewhere, the stream is always emitted in Bifrost's chunk format. Use non-streaming calls for cross-provider chat through this route, or use the [OpenAI SDK integration](by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-overview.md) for cross-provider streaming. See [Request Options](by-subject/bifrost/providers/bifrost-providers-request-options.md) for the full list of x-bf-* headers.
