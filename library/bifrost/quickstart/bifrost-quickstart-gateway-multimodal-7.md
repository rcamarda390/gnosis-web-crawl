---
title: "Multimodal Support: Cohere"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/multimodal.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Multimodal Support: Cohere."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal-6.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal-8.md
---

# Multimodal Support

> Source: https://docs.getbifrost.ai/quickstart/gateway/multimodal.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Multimodal Support: Cohere.

## Cohere

Cohere's API has three mutually exclusive input fields, and Bifrost picks one from the content:

| Content | Cohere field | Models |
| - | - | - |
| Every entry is a single text part | texts[] | v3, v4 |
| Every entry is a single image part | images[] | v3, v4 |
| Anything else (text + image in one entry, multi-part entries) | inputs[] content blocks | v4 only |

```bash theme={null}
curl -X POST http://localhost:8080/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "cohere/embed-v4.0",
    "input": [
      [
        { "type": "text",  "text": "a golden retriever in a park" },
        { "type": "image", "image": { "url": "data:image/jpeg;base64,<base64-encoded-jpeg>" } }
      ]
    ],
    "input_type": "search_document"
  }'
```

* Images must be inline. Pass a data URI in url or data, or raw base64 in data with mime_type set; Cohere does not fetch remote URLs.
* input_type defaults to search_document and is forwarded when set.
* encoding_format maps to Cohere's embedding_types unless you pass embedding_types yourself. When Cohere returns several representations for one input, each is a separate data entry labelled with its encoding_format.
* Image inputs bill on Cohere's image counter, surfaced as usage.prompt_tokens_details.image_tokens and counted into total_tokens, not prompt_tokens.

The drop-in /cohere/v2/embed route accepts Cohere's native texts / images / inputs body for any provider and returns Cohere's native envelope (embeddings, response_type: "embeddings_by_type", meta.billed_units).

## Bedrock

Bedrock embedding models are routed by family, and each family has its own wire format and constraints.

#### Titan

amazon.titan-embed-image-v1 accepts one entry with text and at most one image. The image must be inline in the data field (a data URI or raw base64); Titan cannot fetch URLs, so a url returns 400.

```bash theme={null}
curl -X POST http://localhost:8080/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "bedrock/amazon.titan-embed-image-v1",
    "input": [
      [
        { "type": "text",  "text": "a red square" },
        { "type": "image", "image": { "data": "data:image/png;base64,<base64-encoded-png>" } }
      ]
    ],
    "dimensions": 384
  }'
```

* dimensions (256, 384 or 1024) maps to embeddingConfig.outputEmbeddingLength.
* The text models amazon.titan-embed-text-v1 and v2:0 take one entry per request; a batch returns 400 rather than being collapsed into one vector. encoding_format: "binary" is forwarded as Titan's embeddingTypes on v2.

#### Cohere on Bedrock

cohere.embed-english-v3, cohere.embed-multilingual-v3 and cohere.embed-v4 follow the same texts[] / images[] / inputs[] selection as direct Cohere, with one Bedrock-specific rule: Embed v3 only accepts images[] when input_type is image. Image-only requests therefore go out as images[] with input_type defaulting to image, which both v3 and v4 accept. A caller-supplied input_type is always kept. Mixed text + image entries use inputs[] and need Embed v4.

```bash theme={null}
curl -X POST http://localhost:8080/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "bedrock/cohere.embed-english-v3",
    "input": [
      [ { "type": "image", "image": { "data": "data:image/png;base64,<base64-encoded-png>" } } ]
    ]
  }'
```

#### Amazon Nova

amazon.nova-2-multimodal-embeddings-v1:0 embeds text, image, audio or video, one modality per entry and one entry per request. Mixing modalities returns 400.
