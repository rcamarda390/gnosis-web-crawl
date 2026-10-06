---
title: "vLLM: 6. Rerank"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vllm.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use vLLM: 6. Rerank."
relates_to: ["bifrost-providers-supported-providers-vllm", "bifrost-providers-supported-providers-vllm-2"]
---

# vLLM

> Source: https://docs.getbifrost.ai/providers/supported-providers/vllm.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use vLLM: 6. Rerank.

## 6. Rerank

vLLM supports reranking for pooling/cross-encoder reranker models. Bifrost sends requests to `/v1/rerank` and automatically falls back to `/rerank` when required by your vLLM deployment.

```bash theme={null}
curl -X POST http://localhost:8080/v1/rerank \
  -H "Content-Type: application/json" \
  -d '{
    "model": "vllm/BAAI/bge-reranker-v2-m3",
    "query": "What is machine learning?",
    "documents": [
      {"text": "Machine learning is a subset of AI."},
      {"text": "Python is a programming language."},
      {"text": "Deep learning uses neural networks."}
    ],
    "params": {
      "return_documents": true
    }
  }'
```

<Note>
  Your upstream vLLM server must be started with a rerank-capable model (pooling/cross-encoder task support).
</Note>

***

## 7. Transcriptions

vLLM supports non-streaming and streaming transcription requests through `/v1/audio/transcriptions`. Bifrost sends multipart form data in the OpenAI-compatible format; streaming requests set `stream: true` and consume SSE transcription events.

***

## 8. Count Tokens

Count Tokens uses vLLM's Anthropic-compatible `/v1/messages/count_tokens` endpoint. This route is independent of `use_anthropic_endpoints`, so the upstream vLLM server must expose it even when Chat Completions and Responses use the default OpenAI-compatible endpoints.

***

## Caveats

<Accordion title="Per-key BaseURL Required">
  **Severity**: High
  **Behavior**: vLLM resolves request routing from `vllm_key_config.url`.
  **Impact**: Requests fail without `vllm_key_config.url`, even if a provider-level `network_config.base_url` is present.
</Accordion>

<Accordion title="Error responses with HTTP 200">
  **Severity**: Low\
  **Behavior**: vLLM may return HTTP 200 with an error payload (e.g. `{"error": {"code": 404, "message": "..."}}`) instead of 4xx/5xx.\
  **Impact**: Bifrost normalizes these into standard error responses so clients see consistent error handling.
</Accordion>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
