---
title: "Baseten: Reasoning"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/baseten.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Baseten: Reasoning."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-baseten.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-baseten-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-baseten-4.md
---

# Baseten

> Source: https://docs.getbifrost.ai/providers/supported-providers/baseten.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Baseten: Reasoning.

## Reasoning

reasoning_effort passes through with every level Baseten accepts: none, minimal, low, medium, high, xhigh and max. Models without reasoning ignore it. Baseten returns the thinking as reasoning_content, which Bifrost exposes as the message's reasoning, and keeps it on assistant turns you send back. Reflection's Beam returns a 400 when earlier assistant turns lack it.

GLM 5.2 and Nemotron Ultra turn thinking on through the chat template instead of reasoning_effort. Send it as an extra param:

```json theme={null}
{
  "model": "baseten/zai-org/GLM-5.2",
  "messages": [{"role": "user", "content": "Plan a three-day trip to Kyoto."}],
  "chat_template_args": {"enable_thinking": true}
}
```

## Extra parameters

Extra parameters pass through unchanged, so Baseten-only sampling fields such as top_k, min_p, repetition_penalty, min_tokens and chat_template_args reach the API. Baseten's documented name is chat_template_args, not chat_template_kwargs.

## Streaming

Baseten sends usage on every streamed chunk by default. Bifrost reports it once, on the final chunk, with the cumulative totals.

## Prompt caching

Baseten caches prompt prefixes automatically. Sending the same x-session-affinity value on related requests improves hit rates. A client forwards it as x-bf-eh-x-session-affinity, or you can set it for every request in network_config.extra_headers.

## 2. Responses API

On Model APIs, Responses requests go to Baseten's native /responses, streamed or not. It is stateless: previous_response_id, conversation, background and prompt return 501, so send the full input on every turn.

Baseten's /responses accepts reasoning.effort from minimal to high, a narrower range than chat. Bifrost sends none as minimal, and xhigh or max as high.

Dedicated deployments have no /responses route. For an alias with deployment_url, Bifrost converts the request to chat completions and converts the reply back.

## 3. Embeddings

Embeddings run on dedicated BEI deployments, which serve the OpenAI embeddings shape.

```bash theme={null}
curl -X POST http://localhost:8080/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "baseten/my-embedder",
    "input": ["first document", "second document"]
  }'
```

my-embedder must be an alias with a deployment_url. A request for a model without one, including any Model APIs model, fails before reaching Baseten.

## Rerank

Cross-encoder rerankers deployed on BEI with the /rerank route, such as the ModernBERT reranker in Baseten's BEI examples, serve it under the deployment's /sync base. Set the alias deployment_url to the deployment's /sync/v1 URL, as for embeddings, and Bifrost calls /sync/rerank beside it.

```bash theme={null}
curl -X POST http://localhost:8080/v1/rerank \
  -H "Content-Type: application/json" \
  -d '{
    "model": "baseten/my-reranker",
    "query": "What causes tides?",
    "documents": ["The Moon pulls on the oceans.", "Clouds form from water vapor."],
    "top_n": 1,
    "return_documents": true
  }'
```

| Parameter | BEI handling |
| - | - |
| query | query |
| documents | texts, each document's text in order |
| top_n | applied by Bifrost to the sorted results, since BEI scores every document |
| return_documents | applied by Bifrost, attaching each request document by index |
| max_tokens_per_doc, priority | dropped |

Results come back highest relevance_score first, with each document's index and id. BEI fields such as raw_scores, truncate and truncation_direction pass through as extra params with x-bf-passthrough-extra-params: true.

Baseten's Qwen3 Reranker and zerank recipes are deployed with /predict as their route and take model-specific prompts in inputs. Bifrost doesn't build those prompts, so use a /rerank cross-encoder for /v1/rerank.

## 4. Transcriptions

Dedicated speech-recognition deployments (for example Qwen3 ASR) serve OpenAI's multipart /audio/transcriptions, so /v1/audio/transcriptions works against an alias with deployment_url. Streaming transcription isn't supported, because Baseten's real-time transcription uses its own WebSocket protocol.
