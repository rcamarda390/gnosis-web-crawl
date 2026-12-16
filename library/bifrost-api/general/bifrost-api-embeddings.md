---
title: "Embeddings"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#embeddings
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Embeddings."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-embeddings-2.md
---

# Embeddings

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#embeddings · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Embeddings.

Text embedding generation

Operations: 1.

## POST /v1/embeddings

Create embeddings

Creates an embedding vector representing the input text.

Operation ID: createEmbedding. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/embeddings: request body

Required: yes.

Content type: application/json. Schema: EmbeddingRequest

## POST /v1/embeddings: request body (cont. 1)

- model: string, required. Model in provider/model format
- input: one of: string, array of string, array of integer, array of array of integer, array of one of: array of one of: any, any, any, any, any, any, object, required. Text, pre-tokenized input, or multimodal content
  - variant 1: string. A single text to embed
  - variant 2: array of string. Several texts, one embedding each
  - variant 3: array of integer. A single pre-tokenized input (OpenAI-compatible providers only)
  - variant 4: array of array of integer. Several pre-tokenized inputs (OpenAI-compatible providers only)
  - variant 5: array of one of: array of one of: any, any, any, any, any, any, object. Multimodal form. Each element is one input item and normally produces one embedding; the parts inside an item are aggregated into that single vector. Vertex multimodalembedding@001 instead returns one vector per modality, plus one per video segment when video_config is set. An element may be a bare array of parts, or an object carrying that item's own params.
    - variant 1: array of one of: any, any, any, any, any, any. One content entry - a list of typed parts aggregated into a single embedding
      - type: string, required. One of: text, image, audio, file, video, tokens
      - text: string
      - image: one of: any, any. Exactly one of data or url must be set.
      - audio: one of: any, any. Exactly one of data or url must be set.
      - file: one of: any, any. Exactly one of data or url must be set.
      - video: one of: any, any. Exactly one of data or url must be set.
      - video_config: object. Optional video segment selection, honoured by providers that return per-segment embeddings.
      - tokens: array of integer
    - variant 2: object
      - content: array of one of: any, any, any, any, any, any, required. One content entry - a list of typed parts aggregated into a single embedding
      - params: object
- fallbacks: array of string

## POST /v1/embeddings: request body (cont. 2)

- encoding_format: string. One of: float, base64
- dimensions: integer
- task_type: string. Intended downstream task (Gemini/Vertex text embeddings, e.g. RETRIEVAL_QUERY)
- title: string. Optional document title used alongside task_type=RETRIEVAL_DOCUMENT
- auto_truncate: boolean. Truncate inputs longer than the model's limit instead of erroring (Vertex text embeddings)

## POST /v1/embeddings: responses

Response 200: Successful response. Headers: x-bifrost-cache-hit, x-bifrost-cache-hit-latency-ms, x-bifrost-cache-hit-type, x-bifrost-cache-id, x-bifrost-cache-input-tokens, x-bifrost-cache-model-used, x-bifrost-cache-provider-used, x-bifrost-cache-requested-model, x-bifrost-cache-requested-provider, x-bifrost-cache-similarity, x-bifrost-cache-threshold, x-bifrost-fallback-index, x-bifrost-original-model, x-bifrost-provider, x-bifrost-request-id, x-bifrost-request-type, x-bifrost-resolved-model, x-bifrost-routing-info-alias-model-family, x-bifrost-routing-info-alias-model-id, x-bifrost-routing-info-alias-model-name, x-bifrost-routing-info-is-fallback, x-bifrost-routing-info-key, x-bifrost-routing-info-model, x-bifrost-routing-info-primary-model, x-bifrost-routing-info-primary-provider, x-bifrost-routing-info-provider, x-bifrost-routing-info-requested-model, x-bifrost-routing-info-requested-provider, x-bifrost-routing-info-server-side-fallback-model, x-bifrost-trace-id, x-bifrost-upstream-latency-ms, x-request-id

Content type: application/json. Schema: EmbeddingResponse
