---
title: "vLLM: 6. Rerank"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vllm.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use vLLM: 6. Rerank."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vllm.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vllm-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vllm-4.md
---

# vLLM

> Source: https://docs.getbifrost.ai/providers/supported-providers/vllm.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use vLLM: 6. Rerank.

## 6. Rerank

vLLM supports reranking for pooling/cross-encoder reranker models. Bifrost sends requests to /v1/rerank and automatically falls back to /rerank when required by your vLLM deployment.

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

> [!NOTE]
>
> Your upstream vLLM server must be started with a rerank-capable model (pooling/cross-encoder task support).

## 7. Transcriptions

vLLM supports non-streaming and streaming transcription requests through /v1/audio/transcriptions. Bifrost sends multipart form data in the OpenAI-compatible format; streaming requests set stream: true and consume SSE transcription events.

## 8. Count Tokens

Count Tokens uses vLLM's Anthropic-compatible /v1/messages/count_tokens endpoint. This route is independent of use_anthropic_endpoints, so the upstream vLLM server must expose it even when Chat Completions and Responses use the default OpenAI-compatible endpoints.

## Decisions

vLLM serves [decision models](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md) on POST /v1/systemone, TypeSafe's System One API, from v0.32.0. Every model the server loads is sent there: dedicated checkpoints such as Cloudflare/clef-flash, Cloudflare/clef-omni and vllm-sr/d3 need no extra flag, and a chat model (Qwen3, Qwen3.5, Gemma 4) answers through next-token reads when the server is started with --logprobs-mode processed_logprobs. Use a CUDA 13 build of the image; the -cu129 builds crash on start.

```bash theme={null}
curl http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "vllm/clef-flash",
    "input": "Customer message: I was double charged and nobody replied to my two emails.",
    "questions": [
      { "type": "predicate", "name": "is_frustrated", "instructions": "Is the customer frustrated?" }
    ]
  }'
```

Questions and input are converted as on [TypeSafe](by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md). vLLM-specific behavior:
