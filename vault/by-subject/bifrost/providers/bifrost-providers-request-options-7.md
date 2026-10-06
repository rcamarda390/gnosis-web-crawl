---
title: "Request Options: Send Back Raw Request"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/request-options.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Request Options: Send Back Raw Request."
relates_to: ["bifrost-providers-request-options", "bifrost-providers-request-options-6", "bifrost-providers-request-options-8"]
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/request-options.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Request Options: Send Back Raw Request.

## Send Back Raw Request

**Context Key:** `BifrostContextKeySendBackRawRequest`
**Header:** `x-bf-send-back-raw-request`
**Type:** `bool` (header values: `"true"` or `"false"`)
**Required:** No

Include the exact JSON body sent to the provider alongside Bifrost's standardized response. Accepts `"true"` or `"false"` - either value fully overrides the provider-level `send_back_raw_request` config for this request.

<Warning>
  Per-request overrides are **disabled by default**. You must first enable `allow_per_request_raw_override` in your logging configuration (or in the UI under **Logs Settings**) before this header or context key has any effect. This flag controls only what is **sent back to the caller** - it does not affect log storage. To persist raw bytes in logs, use `x-bf-store-raw-request-response` (gated by `allow_per_request_content_storage_override`).
</Warning>

<Tabs>
  <Tab title="Gateway (cURL)">
    ```bash theme={null}
    curl --location 'http://localhost:8080/v1/chat/completions' \
    --header 'x-bf-send-back-raw-request: true' \
    --header 'Content-Type: application/json' \
    --data '{
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": "Hello!"}]
    }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    ctx := context.Background()
    ctx = context.WithValue(ctx, schemas.BifrostContextKeySendBackRawRequest, true)

    response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
    Provider: schemas.OpenAI,
    Model: "gpt-4o-mini",
    Input: messages,
    })

    // Access raw request
    if response.ChatResponse != nil {
    rawReq := response.ChatResponse.ExtraFields.RawRequest
    }

    ```
  </Tab>
</Tabs>

The raw request appears in `extra_fields.raw_request`:

## Send Back Raw Request (cont. 1)

```json theme={null}
{
    "choices": [...],
    "usage": {...},
    "extra_fields": {
        "provider": "openai",
        "raw_request": {
            // Exact JSON sent to the provider
        }
    }
}
```

## Send Back Raw Response

**Context Key:** `BifrostContextKeySendBackRawResponse`\
**Header:** `x-bf-send-back-raw-response`\
**Type:** `bool` (header values: `"true"` or `"false"`)\
**Required:** No

Include the original provider response alongside Bifrost's standardized response format. Accepts `"true"` or `"false"` - either value fully overrides the provider-level `send_back_raw_response` config for this request.

<Warning>
  Per-request overrides are **disabled by default**. You must first enable `allow_per_request_raw_override` in your logging configuration (or in the UI under **Logs Settings**) before this header or context key has any effect. This flag controls only what is **sent back to the caller** - it does not affect log storage. To persist raw bytes in logs, use `x-bf-store-raw-request-response` (gated by `allow_per_request_content_storage_override`).
</Warning>

<Tabs>
  <Tab title="Gateway (cURL)">
    ```bash theme={null}
    curl --location 'http://localhost:8080/v1/chat/completions' \
    --header 'x-bf-send-back-raw-response: true' \
    --header 'Content-Type: application/json' \
    --data '{
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": "Hello!"}]
    }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    ctx := context.Background()
    ctx = context.WithValue(ctx, schemas.BifrostContextKeySendBackRawResponse, true)

    response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
    Provider: schemas.OpenAI,
    Model: "gpt-4o-mini",
    Input: messages,
    })

    // Access raw response
    if response.ChatResponse != nil {
    rawResp := response.ChatResponse.ExtraFields.RawResponse
    }

    ```
  </Tab>
</Tabs>

The raw response appears in `extra_fields.raw_response`:

## Send Back Raw Response (cont. 1)

```json theme={null}
{
    "choices": [...],
    "usage": {...},
    "extra_fields": {
        "provider": "openai",
        "raw_response": {
            // Original provider response here
        }
    }
}
```
