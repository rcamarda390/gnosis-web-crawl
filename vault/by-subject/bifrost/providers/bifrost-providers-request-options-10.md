---
title: "Request Options: Disable Content Logging (Per-Request) (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/request-options.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Request Options: Disable Content Logging (Per-Request) (cont. 1)."
relates_to: ["bifrost-providers-request-options", "bifrost-providers-request-options-9", "bifrost-providers-request-options-11"]
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/request-options.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Request Options: Disable Content Logging (Per-Request) (cont. 1).

## Disable Content Logging (Per-Request) (cont. 1)

  <Tab title="Go SDK">
    ```go theme={null}
    ctx := context.Background()
    bfCtx := schemas.NewBifrostContext(ctx, schemas.NoDeadline)

    // Suppress content logging for this request
    bfCtx.SetValue(schemas.BifrostContextKeyDisableContentLogging, true)

    response, err := client.ChatCompletionRequest(bfCtx, &schemas.BifrostChatRequest{
    Provider: schemas.OpenAI,
    Model: "gpt-4o-mini",
    Input: messages,
    })

    ```
  </Tab>
</Tabs>

**Prerequisite:** `allow_per_request_content_storage_override` must be `true` in the logging plugin config (set in `config.json` or via the UI).

**Precedence (when override is enabled):** The per-request value takes precedence over the global `disable_content_logging` setting. A value of `true` suppresses content; `false` forces content on.

<Note>
  This flag affects only what is written to the log record (messages, params, tool results, raw request/response). Token counts, latency, cost, status, and routing metadata are always logged regardless of this setting.
</Note>

## Passthrough Extra Parameters

**Context Key:** `BifrostContextKeyPassthroughExtraParams`
**Header:** `x-bf-passthrough-extra-params`
**Type:** `bool` (header value: `"true"`)
**Required:** No

Enable passthrough mode for extra parameters. When enabled, any parameters in `extra_params` (or provider-specific extra parameter fields) will be merged directly into the request sent to the provider.

How parameters are collected depends on the entrypoint:

* Standard inference routes such as `/v1/chat/completions`, `/v1/responses`, `/v1/embeddings`, and `/v1/images/generations` collect all unknown top-level JSON fields as extra parameters.
* OpenAI integration routes under `/openai` preserve the OpenAI request shape, so provider-specific fields must be put under `extra_params`.

<Tabs>
  <Tab title="Standard Inference Routes">
    ```bash theme={null}
    curl --location 'http://localhost:8080/v1/chat/completions' \
    --header 'x-bf-passthrough-extra-params: true' \
    --header 'Content-Type: application/json' \
    --data '{
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": "Hello!"}],
        "custom_param": "value",
        "nested_param": {
            "a": "value",
            "b": 123
        }
    }'
    ```
  </Tab>

  <Tab title="OpenAI Integration">
    ```bash theme={null}
    curl --location 'http://localhost:8080/openai/chat/completions' \
    --header 'x-bf-passthrough-extra-params: true' \
    --header 'Content-Type: application/json' \
    --data '{
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": "Hello!"}],
        "extra_params": {
            "custom_param": "value",
            "nested_param": {
                "a": "value",
                "b": 123
            }
        }
    }'
    ```
  </Tab>

## Passthrough Extra Parameters (cont. 1)

  <Tab title="Go SDK">
    ```go theme={null}
    ctx := schemas.NewBifrostContext(context.Background(), schemas.NoDeadline)
    ctx.SetValue(schemas.BifrostContextKeyPassthroughExtraParams, true)

    response, err := client.ChatCompletionRequest(ctx, &schemas.BifrostChatRequest{
    Provider: schemas.OpenAI,
    Model: "gpt-4o-mini",
    Input: messages,
    Params: &schemas.ChatParameters{
    ExtraParams: map[string]interface{}{
    "custom_param": "value",
    "nested_param": map[string]interface{}{
    "a": "value",
    "b": 123,
    },
    },
    },
    })

    ```
  </Tab>
</Tabs>

<Note>
  * Only works for JSON requests, not multipart/form-data requests
  * Parameters already handled by Bifrost are not duplicated
  * Nested parameters are merged recursively with existing structures
</Note>
