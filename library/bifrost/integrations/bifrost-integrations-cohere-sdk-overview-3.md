---
title: "Overview: Embeddings"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/cohere-sdk/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview: Embeddings."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-cohere-sdk-overview.md
  - by-subject/bifrost/integrations/bifrost-integrations-cohere-sdk-overview-2.md
  - by-subject/bifrost/integrations/bifrost-integrations-cohere-sdk-overview-4.md
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/cohere-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview: Embeddings.

## Embeddings

/cohere/v2/embed accepts all three of Cohere's input fields and returns Cohere's native envelope (embeddings, response_type, meta.billed_units) for every provider.

| Field | Content | Notes |
| - | - | - |
| texts | Array of strings | Works against any provider that supports embeddings. |
| images | Array of base64 data URIs | Image-only embeddings. input_type should be image. |
| inputs | Array of { "content": [ ... ] } with text and image_url blocks | Mixed text + image in one vector. Cohere Embed v4 and other multimodal models. |

input_type, embedding_types, truncate and output_dimension are forwarded. When embedding_types lists several formats, each comes back under its own key in embeddings (float, int8, uint8, binary, ubinary, base64).

## Embeddings (cont. 1)

> [tab] Python
>
> ```python theme={null}
> import base64
> import cohere
>
> co = cohere.ClientV2(
>     base_url="http://localhost:8080/cohere",
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
> )
>
> # Text embeddings
> response = co.embed(
>     model="embed-v4.0",
>     texts=["a golden retriever playing fetch", "a cat asleep on a sofa"],
>     input_type="search_document",
>     embedding_types=["float", "int8"],
> )
> print(len(response.embeddings.float_[0]), len(response.embeddings.int8[0]))
>
> # Image embeddings
> with open("photo.jpg", "rb") as f:
>     image_uri = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()
>
> response = co.embed(
>     model="embed-v4.0",
>     images=[image_uri],
>     input_type="image",
>     embedding_types=["float"],
> )
>
> # Mixed text + image in one vector
> response = co.embed(
>     model="embed-v4.0",
>     inputs=[
>         cohere.EmbedInput(
>             content=[
>                 {"type": "text", "text": "a golden retriever in a park"},
>                 {"type": "image_url", "image_url": {"url": image_uri}},
>             ]
>         )
>     ],
>     input_type="search_document",
>     embedding_types=["float"],
> )
> ```

## Embeddings (cont. 2)

> [tab] JavaScript
>
> ```javascript theme={null}
> import fs from "node:fs";
> import { CohereClientV2 } from "cohere-ai";
>
> const cohere = new CohereClientV2({
>   baseUrl: "http://localhost:8080/cohere",
>   token: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
> });
>
> // Text embeddings
> const textResponse = await cohere.embed({
>   model: "embed-v4.0",
>   texts: ["a golden retriever playing fetch", "a cat asleep on a sofa"],
>   inputType: "search_document",
>   embeddingTypes: ["float", "int8"],
> });
>
> // Image embeddings
> const imageUri = "data:image/jpeg;base64," + fs.readFileSync("photo.jpg").toString("base64");
>
> const imageResponse = await cohere.embed({
>   model: "embed-v4.0",
>   images: [imageUri],
>   inputType: "image",
>   embeddingTypes: ["float"],
> });
>
> // Mixed text + image in one vector
> const mixedResponse = await cohere.embed({
>   model: "embed-v4.0",
>   inputs: [
>     {
>       content: [
>         { type: "text", text: "a golden retriever in a park" },
>         { type: "image_url", imageUrl: { url: imageUri } },
>       ],
>     },
>   ],
>   inputType: "search_document",
>   embeddingTypes: ["float"],
> });
> ```

Images must be inline data URIs; Cohere does not fetch remote URLs. Which modalities a non-Cohere model accepts through this route follows the model, not the SDK: see the [multimodal embeddings support matrix](https://docs.getbifrost.ai/providers/supported-providers/overview.md#multimodal-embeddings).
