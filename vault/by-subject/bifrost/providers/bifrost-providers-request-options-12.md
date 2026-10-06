---
title: "Request Options: Extra Headers (x-bf-eh-\\*)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/request-options.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Request Options: Extra Headers (x-bf-eh-\\*)."
relates_to: ["bifrost-providers-request-options", "bifrost-providers-request-options-11", "bifrost-providers-request-options-13"]
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/request-options.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Request Options: Extra Headers (x-bf-eh-\*).

## Extra Headers (x-bf-eh-\*)

**Context Key:** `BifrostContextKeyExtraHeaders`\
**Header Pattern:** `x-bf-eh-{header-name}`\
**Type:** `map[string][]string`\
**Required:** No

Pass custom headers to providers. The `x-bf-eh-` prefix is stripped before forwarding.

<Tabs>
  <Tab title="Gateway (cURL)">
    ```bash theme={null}
    curl --location 'http://localhost:8080/v1/chat/completions' \
    --header 'x-bf-eh-user-id: user-123' \
    --header 'x-bf-eh-tracking-id: trace-456' \
    --header 'Content-Type: application/json' \
    --data '{
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": "Hello!"}]
    }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    extraHeaders := map[string][]string{
        "user-id":     {"user-123"},
        "tracking-id": {"trace-456"},
    }
    ctx := context.Background()
    ctx = context.WithValue(ctx, schemas.BifrostContextKeyExtraHeaders, extraHeaders)

    response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
    Provider: schemas.OpenAI,
    Model: "gpt-4o-mini",
    Input: messages,
    })

    ```
  </Tab>
</Tabs>

The headers `x-bf-eh-user-id` and `x-bf-eh-tracking-id` are forwarded to the provider as `user-id` and `tracking-id` respectively.

When the OTel plugin is enabled, each forwarded header is also attached to the `llm.call` span as a `gen_ai.request.extra_header.<name>` attribute, so the same metadata you send to the provider is searchable in your observability backend without extra wiring.

**Example use cases:**

* User identification: `x-bf-eh-user-id`, `x-bf-eh-tenant-id`
* Request tracking: `x-bf-eh-correlation-id`, `x-bf-eh-trace-id`
* Custom metadata: `x-bf-eh-department`, `x-bf-eh-cost-center`
* A/B testing: `x-bf-eh-experiment-id`, `x-bf-eh-variant`

**Example: forwarding a session ID**

## Extra Headers (x-bf-eh-\*) (cont. 1)

Send a stable `session-id` for each user session so every LLM call shares the same value on both the provider request and the OTel span:

```bash theme={null}
curl --location 'http://localhost:8080/v1/chat/completions' \
--header 'x-bf-eh-session-id: sess-abc-123' \
--header 'Content-Type: application/json' \
--data '{
    "model": "openai/gpt-4o-mini",
    "messages": [{"role": "user", "content": "Hello!"}]
}'
```

Result:

* Provider receives `session-id: sess-abc-123` in the request headers.
* OTel `llm.call` span gets attribute `gen_ai.request.extra_header.session-id = "sess-abc-123"` so you can filter or group traces by session in Grafana, Datadog, Honeycomb, Langfuse, etc.

## Semantic Cache Options

These options control semantic caching behavior.

## Cache Key

**Context Key:** `semanticcache.CacheKey`
**Header:** `x-bf-cache-key`
**Type:** `string`
**Required:** No

Specify a custom cache key for semantic cache lookups.

<Tabs>
  <Tab title="Gateway (cURL)">
    ```bash theme={null}
    curl --location 'http://localhost:8080/v1/chat/completions' \
    --header 'x-bf-cache-key: custom-key-123' \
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
    ctx = context.WithValue(ctx, semanticcache.CacheKey, "custom-key-123")

    response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
    Provider: schemas.OpenAI,
    Model: "gpt-4o-mini",
    Input: messages,
    })

    ```
  </Tab>
</Tabs>
