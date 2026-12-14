---
title: "Sarvam AI: 1. Chat Completions"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/sarvam.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Sarvam AI: 1. Chat Completions."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sarvam.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sarvam-3.md
---

# Sarvam AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/sarvam.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Sarvam AI: 1. Chat Completions.

## 1. Chat Completions

Sarvam's Token Factory v2 chat completions endpoint is OpenAI-compatible, so Bifrost delegates to the shared OpenAI implementation. For full parameter reference, message handling, tool conversion, and streaming behavior, see [OpenAI Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).

### Available Models

| Model | Context Window | Notes |
| - | - | - |
| sarvam-105b | 128,000 | Sarvam's flagship Indic model; reasoning on by default |
| sarvam-105b-conversations | 32,000 | Conversation-tuned variant of sarvam-105b; no reasoning |
| glm5.3 | 1,048,576 | Reasoning model |
| glm5.3-flash | 1,048,576 | Faster, lower-cost reasoning model |
| gemma4 | 262,144 | Google Gemma 4; reasoning available, off by default |
| deepseekv4.1-flash-1017 | 1,048,576 | DeepSeek V4.1 Flash; reasoning model |

> [!NOTE]
>
> Breaking change. sarvam-30b is not served by Token Factory v2; a request for it returns 404. Replace it with sarvam-105b.

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "sarvam/glm5.3-flash",
    "messages": [{"role": "user", "content": "Namaste!"}]
  }'
```

> [!NOTE]
>
> Reasoning models. sarvam-105b, glm5.3, glm5.3-flash, and deepseekv4.1-flash-1017 reason by default; gemma4 supports reasoning but leaves it off unless requested. Reasoning tokens count toward max_tokens; with a small budget the response can return empty content and finish_reason: "length". Use at least 1024 output tokens for reasoning models. Set reasoning_effort to low, high, or max; GLM models reject medium and xhigh.

## 2. Responses API

Bifrost converts the Responses API format to Chat Completions internally, then converts the response back:

```
BifrostResponsesRequest
  → ToChatRequest()
  → ChatCompletion
  → ToBifrostResponsesResponse()
```

Same parameter support as Chat Completions with response format differences (output items instead of message content). Bifrost does not forward previous_response_id, conversation, or background: true on this path: the request is converted to Chat Completions, which has no equivalent, so they are dropped. Set reasoning.effort to low, high, or max.

## 3. Decisions (Sarvam Prism)

Sarvam Prism is a decision model served by POST /v2/systemone. It returns calibrated probabilities for typed questions instead of text, so it is reached through Bifrost's /v1/decisions route, not chat.

| Bifrost question type | Sarvam question type | Answer |
| - | - | - |
| predicate | noul | probability in \[0,1] |
| choice | choice | the option with the highest probability |
| score | score | probability-weighted level index |

Limits: 32,768 tokens per question (state + question + options), 2-255 options per choice, and 2-10 levels per score. Images and box questions are refused locally. Streaming is not supported: stream, temperature, and max_tokens are dropped by Bifrost, and Sarvam returns 422 for them if they are forwarded as extra params. Each request must finish within 60 seconds.

```bash theme={null}
curl -X POST http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "sarvam/sarvam-prism",
    "input": "Customer: I was double charged and nobody replied.",
    "questions": [
      {"type": "predicate", "name": "is_frustrated", "instructions": "Is the customer frustrated?"}
    ]
  }'
```

> [!NOTE]
>
> sarvam-prism appears in the model list, but it is not a chat model: a chat request for it fails upstream with model_call_failed. Do not add it to blacklisted_models to hide it, because that list gates key selection and /v1/decisions would then fail with no keys found that support model.
