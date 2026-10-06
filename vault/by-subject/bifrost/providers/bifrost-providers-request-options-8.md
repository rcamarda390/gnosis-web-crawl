---
title: "Request Options: Store Raw Request/Response"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/request-options.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Request Options: Store Raw Request/Response."
relates_to: ["bifrost-providers-request-options", "bifrost-providers-request-options-7", "bifrost-providers-request-options-9"]
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/request-options.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Request Options: Store Raw Request/Response.

## Store Raw Request/Response

**Context Key:** `BifrostContextKeyStoreRawRequestResponse`\
**Header:** `x-bf-store-raw-request-response`\
**Type:** `bool` (header values: `"true"` or `"false"`)\
**Required:** No

Persist the raw provider request and response in the log record. Accepts `"true"` or `"false"` - either value fully overrides the provider-level `store_raw_request_response` config for this request.

This is orthogonal to the send-back flags: enabling this does not affect whether raw data appears in the API response, and enabling send-back does not automatically store raw data in logs. Use this when you want observability into provider payloads without necessarily exposing them to the caller, or combine it with `x-bf-send-back-raw-*` to do both.

<Warning>
  Per-request overrides are **disabled by default**. You must first enable `allow_per_request_content_storage_override` in your logging configuration (or in the UI under **Logs Settings**) before this header or context key has any effect. Note that this is gated by the **content storage** override, not the raw override - `allow_per_request_raw_override` only gates `x-bf-send-back-raw-request` and `x-bf-send-back-raw-response` (sending raw bytes back to the caller).
</Warning>

<Warning>
  **Content logging must also be enabled for raw bytes to be persisted.** The logging plugin only writes raw bytes when content logging is on - i.e. either global `disable_content_logging` is `false`, or the request sets `x-bf-disable-content-logging: false` (with `allow_per_request_content_storage_override` enabled). If content logging is off, raw bytes are dropped from the log row even when `x-bf-store-raw-request-response: true`.
</Warning>

## Store Raw Request/Response (cont. 1)

<Tabs>
  <Tab title="Gateway (cURL)">
    ```bash theme={null}
    curl --location 'http://localhost:8080/v1/chat/completions' \
    --header 'x-bf-store-raw-request-response: true' \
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
    ctx = context.WithValue(ctx, schemas.BifrostContextKeyStoreRawRequestResponse, true)

    response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
    Provider: schemas.OpenAI,
    Model: "gpt-4o-mini",
    Input: messages,
    })
    // Raw data is persisted in the log record.
    // ExtraFields.RawRequest/RawResponse are nil unless send-back flags are also enabled.

    ```
  </Tab>
</Tabs>

<Note>
  `x-bf-store-raw-request-response` only has effect when the logging plugin is active - raw data is written to the log record by the logging plugin. Without it, enabling this flag captures the data but nothing persists it.

  `x-bf-store-raw-request-response` and `x-bf-send-back-raw-*` are orthogonal - you can enable any combination. Enabling store does not send data back to the caller; enabling send-back does not persist data in logs. Enable both to do both.
</Note>
