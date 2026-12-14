---
title: "Async Inference"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/async-inference.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Async Inference."
relates_to:
  - by-subject/bifrost/features/bifrost-features-async-inference-2.md
---

# Async Inference

> Source: https://docs.getbifrost.ai/features/async-inference.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Async Inference.

> Submit inference requests asynchronously and poll for results later.

## Overview

Async inference uses a fire-and-forget pattern for gateway requests: submit a normal inference payload to an async endpoint, get a job_id immediately, and poll later for the final result.

> [!NOTE]
>
> This is a gateway-only feature and is not available in the Go SDK and requires a Logs Store to be configured.

> [!TIP]
>
> Prefer to be notified instead of polling? Register a [Webhook](by-subject/bifrost/features/bifrost-features-webhooks.md) endpoint, then name it in the x-bf-async-webhook header on submit and Bifrost delivers a signed callback the moment that job completes or fails.

## How It Works

```mermaid theme={null}
sequenceDiagram
    participant Client
    participant Gateway as Bifrost Gateway
    participant Worker as Async Worker
    participant Provider

    Client->>Gateway: POST /v1/async/chat/completions
    Gateway-->>Client: 202 Accepted + {id, status: "pending"}
    Gateway->>Worker: Queue async job
    Worker->>Provider: Execute inference request
    Provider-->>Worker: Response or error

    Client->>Gateway: GET /v1/async/chat/completions/{job_id}
    alt Job pending or processing
        Gateway-->>Client: 202 Accepted + status
    else Job completed or failed
        Gateway-->>Client: 200 OK + result/error
    end
```

## Supported Endpoints

Streaming is not supported on async endpoints.

| Request Type | Submit (POST) | Poll (GET) |
| - | - | - |
| Text completions | /v1/async/completions | /v1/async/completions/{job_id} |
| Chat completions | /v1/async/chat/completions | /v1/async/chat/completions/{job_id} |
| Responses API | /v1/async/responses | /v1/async/responses/{job_id} |
| Embeddings | /v1/async/embeddings | /v1/async/embeddings/{job_id} |
| Speech | /v1/async/audio/speech | /v1/async/audio/speech/{job_id} |
| Transcriptions | /v1/async/audio/transcriptions | /v1/async/audio/transcriptions/{job_id} |
| Image generations | /v1/async/images/generations | /v1/async/images/generations/{job_id} |
| Image edits | /v1/async/images/edits | /v1/async/images/edits/{job_id} |
| Image variations | /v1/async/images/variations | /v1/async/images/variations/{job_id} |
| OCR | /v1/async/ocr | /v1/async/ocr/{job_id} |
| Rerank | /v1/async/rerank | /v1/async/rerank/{job_id} |

## Submitting a Request

Use the same JSON body as the synchronous endpoint, but switch to the /v1/async/ path.

```bash theme={null}
curl -X POST http://localhost:8080/v1/async/chat/completions \
  -H "Content-Type: application/json" \
  -H "x-bf-vk: sk-bf-your-virtual-key" \
  -H "x-bf-async-job-result-ttl: 3600" \
  -H "x-bf-async-webhook: order-events" \
  -d '{
    "model": "openai/gpt-4o-mini",
    "messages": [
      {
        "role": "user",
        "content": "Summarize the latest release notes in 3 bullets"
      }
    ]
  }'
```

Response (202 Accepted)

```json theme={null}
{
  "id": "1e89b165-d4fe-49e8-beb2-3e157f2df02f",
  "status": "pending",
  "created_at": "2026-02-19T08:10:17.831Z"
}
```
