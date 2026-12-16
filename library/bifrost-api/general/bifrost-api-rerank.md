---
title: "Rerank"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#rerank
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Rerank."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-rerank-2.md
---

# Rerank

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#rerank · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Rerank.

Document reranking by relevance to a query

Operations: 1.

## POST /v1/rerank

Rerank documents

Reorders input documents by relevance to a query.

Operation ID: rerankDocuments. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/rerank: request body

Required: yes.

Content type: application/json. Schema: RerankRequest

- model: string, required. Model in provider/model format
- query: string, required. Query used to score and reorder documents
- documents: array of RerankDocument, required. Documents to rerank
  - text: string, required. Document text content
  - id: string. Optional document identifier
  - meta: object. Optional document metadata
- fallbacks: array of string. Fallback models in provider/model format
- top_n: integer. Maximum number of ranked results to return
- max_tokens_per_doc: integer. Maximum tokens to consider per document (provider-dependent)
- priority: integer. Request priority hint (provider-dependent)
- return_documents: boolean. Whether to include document content in each result

## POST /v1/rerank: responses

Response 200: Successful response

Content type: application/json. Schema: RerankResponse

## POST /v1/rerank: responses (cont. 1)

- id: string. Unique identifier for the rerank response
- results: array of RerankResult, required. Ranked results ordered by relevance score descending
  - index: integer, required. Index into the original documents array
  - relevance_score: number, required. Relevance score for this document
  - document: RerankDocument
    - (fields of RerankDocument listed above)
- model: string, required. Model used to perform reranking
- usage: BifrostLLMUsage. Token usage information
  - prompt_tokens: integer. Total input tokens including any prompt-cache tokens (read + write). Subtract prompt_tokens_details.cached_read_tokens and prompt_tokens_details.cached_write_tokens to get the non-cached portion.
  - prompt_tokens_details: ChatPromptTokensDetails
    - text_tokens: integer
    - audio_tokens: integer
    - image_tokens: integer
    - cached_read_tokens: integer. Tokens served from the prompt cache (cache hit). These tokens are already included in prompt_tokens and are billed at the reduced cache-read rate. Populated for all providers that support prompt caching (Anthropic, Bedrock, OpenAI, Gemini, xAI, etc.).
    - cached_write_tokens: integer. Tokens written to the prompt cache on this request (cache creation / write). These tokens are already included in prompt_tokens and are billed at the cache-creation rate. Populated for providers that separately report cache write tokens (Anthropic, Bedrock).
  - completion_tokens: integer. Number of output/completion tokens generated.
  - completion_tokens_details: ChatCompletionTokensDetails
    - text_tokens: integer
    - accepted_prediction_tokens: integer
    - audio_tokens: integer
    - citation_tokens: integer
    - num_search_queries: integer. Deprecated, use tool_usage.web_search.num_requests. Will be removed in 3.0.0.. Deprecated
    - reasoning_tokens: integer
    - image_tokens: integer
    - rejected_prediction_tokens: integer
  - total_tokens: integer
