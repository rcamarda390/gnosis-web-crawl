---
title: "MiniMax: Request parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/minimax.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MiniMax: Request parameters."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-minimax.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-minimax-3.md
---

# MiniMax

> Source: https://docs.getbifrost.ai/providers/supported-providers/minimax.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MiniMax: Request parameters.

## Request parameters

MiniMax supports the OpenAI chat parameters it documents: max_completion_tokens, temperature (0 to 2), top_p, tools, stream, stream_options and service_tier. For the full parameter reference, see [OpenAI Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).

Current text models are MiniMax-M3, MiniMax-M3.1-Flash-Preview (M Plan only), MiniMax-M2.7, MiniMax-M2.5 and MiniMax-M2.1, plus -highspeed variants of the M2.x models. MiniMax closes M2.5 and M2.7 to new users on October 19, 2026 and retires them on November 18, 2026.

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "minimax/MiniMax-M3",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

### Reasoning

Bifrost sends reasoning_split: true on every chat request, so MiniMax returns its thinking in reasoning_content and Bifrost exposes it as the message's reasoning. If you set reasoning_split yourself through extra params, Bifrost leaves it alone.

reasoning_effort maps to MiniMax's own values, with two adjustments:

| Bifrost value | Sent to MiniMax |
| - | - |
| minimal | low |
| low, medium, high, xhigh, max | unchanged |
| none | thinking: {"type": "disabled"} and no reasoning_effort |
| none on MiniMax-M3.1-Flash-Preview | nothing; the model always thinks and rejects both none and disabled |

The M2.x models ignore thinking.type: disabled, so they keep thinking either way.

### Extra parameters

Extra parameters pass through, so MiniMax-only fields like thinking, service_tier or reasoning_split reach the API unchanged.

### Errors

MiniMax sometimes returns HTTP 200 with a non-zero base_resp.status_code. Bifrost turns those into errors with a matching HTTP status. For example, 1002 becomes 429, 1004 becomes 401, 1008 (insufficient balance) becomes 402, and 1026/1027 (sensitive content) become 400.

## 2. Responses API

Bifrost converts Responses API requests to Chat Completions and converts the result back. Streaming Responses requests go through Chat Completions streaming the same way.

```
BifrostResponsesRequest
  → ToChatRequest()
  → ChatCompletion
  → ToBifrostResponsesResponse()
```

## 3. List Models

Lists models from MiniMax's OpenAI-compatible /v1/models.

## 4. Image Generation

image-01 generates up to 9 images per request.

```bash theme={null}
curl -X POST http://localhost:8080/v1/images/generations \
  -H "Content-Type: application/json" \
  -d '{
    "model": "minimax/image-01",
    "prompt": "A lighthouse at dusk, oil painting",
    "n": 2,
    "size": "1024x1024"
  }'
```

| Bifrost parameter | MiniMax field | Notes |
| - | - | - |
| prompt | prompt | Up to 1500 characters |
| n | n | 1 to 9 |
| size | width + height | When both sides are 512 to 2048 and divisible by 8. Otherwise Bifrost picks the closest supported aspect ratio. |
| aspect_ratio | aspect_ratio | 1:1, 16:9, 4:3, 3:2, 2:3, 3:4, 9:16, 21:9. Takes priority over size. |
| response_format | response_format | b64_json becomes base64. MiniMax image URLs expire after 24 hours. |
| seed | seed | |
| extra_params.prompt_optimizer | prompt_optimizer | |

If content safety blocks every image, the request fails with a 400 instead of returning an empty list.

## 5. Video Generation

MiniMax video generation is asynchronous. Create a task, poll it, then download the result.

```bash theme={null}
curl -X POST http://localhost:8080/v1/videos \
  -H "Content-Type: application/json" \
  -d '{
    "model": "minimax/MiniMax-H3",
    "prompt": "A paper boat drifting down a rainy street",
    "seconds": "6",
    "size": "1280x720"
  }'
```

| Operation | Endpoint | Notes |
| - | - | - |
| Create | POST /v1/videos | Returns a queued job ID |
| Get status | GET /v1/videos/{id} | Poll until status: completed. MiniMax keeps tasks for 7 days. |
| Download content | GET /v1/videos/{id}/content | Fetches the MP4 from the signed URL on the task |
| Cancel or delete | DELETE /v1/videos/{id} | Cancels a queued task or deletes a finished one |
