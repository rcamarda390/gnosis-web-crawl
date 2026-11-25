---
title: "Overview: Adding Custom Headers"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/cohere-sdk/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview: Adding Custom Headers."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-cohere-sdk-overview.md
  - by-subject/bifrost/integrations/bifrost-integrations-cohere-sdk-overview-4.md
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/cohere-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview: Adding Custom Headers.

## Adding Custom Headers

Pass custom headers required by Bifrost plugins (like governance, telemetry, etc.):

> [tab] Python
>
> ```python theme={null}
> import cohere
> import httpx
>
> # Sending the virtual key through both fields requires dual_credential_conflict_behavior to be set to "prefer_vk".
> co = cohere.ClientV2(
>     base_url="http://localhost:8080/cohere",
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
>     httpx_client=httpx.Client(
>         headers={
>             "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
>         }
>     ),
> )
>
> response = co.chat(
>     model="command-a-03-2025",
>     messages=[{"role": "user", "content": "Hello with custom headers!"}],
> )
> ```

> [tab] JavaScript
>
> ```javascript theme={null}
> import { CohereClientV2 } from "cohere-ai";
>
> // Sending the virtual key through both fields requires dual_credential_conflict_behavior to be set to "prefer_vk".
> const cohere = new CohereClientV2({
>   baseUrl: "http://localhost:8080/cohere",
>   token: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
>   headers: {
>     "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
>   },
> });
>
> // Headers can also be set per request
> const response = await cohere.chat(
>   {
>     model: "command-a-03-2025",
>     messages: [{ role: "user", content: "Hello with custom headers!" }],
>   },
>   { headers: { "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>" } }
> );
> ```

## Supported Features

The Cohere integration supports the four routes above for any model Bifrost can reach. Operations the Cohere API does not expose (text completions, image generation, speech, transcription, files, batch) are not available on /cohere; use the [OpenAI SDK integration](by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-overview.md) or the native /v1 endpoints for those.

Known differences from calling Cohere directly:

* Streaming and tokenize need raw responses. Native Cohere stream events and the native tokenize response are passed through only when send_back_raw_response is enabled for the Cohere provider (or the x-bf-send-back-raw-response header is set). Otherwise both fall back to Bifrost's own shape, even for Cohere models.
* Cross-provider streaming on /v2/chat always emits Bifrost's chunk format rather than Cohere's event stream, regardless of the raw-response setting.
* Cross-provider tokenize always returns Bifrost's count-tokens response rather than Cohere's tokens / token_strings shape.
* Native passthrough: with raw responses enabled and the model served by Cohere, chat, embed, rerank and tokenize responses are returned exactly as Cohere sent them. Without raw responses, non-streaming chat, embed and rerank are rebuilt from Bifrost's format into Cohere's shape, so they still parse in the SDK.

## Next Steps

* [OpenAI SDK](by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-overview.md) - GPT integration patterns
* [Anthropic SDK](by-subject/bifrost/integrations/bifrost-integrations-anthropic-sdk-overview.md) - Claude integration patterns
* [Google GenAI SDK](by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-overview.md) - Gemini integration patterns
* [Cohere Provider](https://docs.getbifrost.ai/providers/supported-providers/cohere.md) - Parameter mapping and provider configuration
* [Multimodal Embeddings](https://docs.getbifrost.ai/quickstart/gateway/multimodal.md#multimodal-embeddings) - Image, audio, video and PDF embeddings
* [Configuration](https://docs.getbifrost.ai/quickstart/README) - Bifrost setup and configuration
