---
title: "Cohere Integration: POST /cohere/v2/rerank"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#cohere-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Cohere Integration: POST /cohere/v2/rerank."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-cohere-integration.md
  - by-subject/bifrost-api/general/bifrost-api-cohere-integration-3.md
---

# Cohere Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#cohere-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Cohere Integration: POST /cohere/v2/rerank.

## POST /cohere/v2/rerank

Rerank documents (Cohere format)

Reranks a list of documents against a query using Cohere's v2 Rerank
API. The request body matches Cohere's native format.

Operation ID: cohereRerank. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /cohere/v2/rerank: request body

Required: yes.

Content type: application/json. Schema: object

- model: string, required. Cohere rerank model identifier (e.g. rerank-english-v3.0).
- query: string, required. Query string to rank documents against.
- documents: array of one of: string, object, required. Documents to rerank. Strings or objects with a text field.
  - variant 2: object
    - text: string, required
- top_n: integer. Return only the top N reranked results.
- return_documents: boolean. Include the original document text in the response.
- max_tokens_per_doc: integer. Truncate each document to this token limit before ranking.

### POST /cohere/v2/rerank: responses

Response 200: Successful response

Content type: application/json. Schema: object

- id: string
- results: array of object
  - index: integer
  - relevance_score: number
  - document: object
- meta: object

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
