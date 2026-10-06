---
title: "Request Options: Maxim Generation ID"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/request-options.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Request Options: Maxim Generation ID."
relates_to: ["bifrost-providers-request-options", "bifrost-providers-request-options-14", "bifrost-providers-request-options-16"]
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/request-options.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Request Options: Maxim Generation ID.

## Maxim Generation ID

**Context Key:** `maxim.GenerationIDKey`
**Header:** `x-bf-maxim-generation-id`
**Type:** `string`
**Required:** No

Set the Maxim generation ID for request correlation.

<Tabs>
  <Tab title="Gateway (cURL)">
    ```bash theme={null}
    curl --location 'http://localhost:8080/v1/chat/completions' \
    --header 'x-bf-maxim-generation-id: gen-12345' \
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
    ctx = context.WithValue(ctx, maxim.GenerationIDKey, "gen-12345")

    response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
    Provider: schemas.OpenAI,
    Model: "gpt-4o-mini",
    Input: messages,
    })

    ```
  </Tab>
</Tabs>

## Unified dimensions (x-bf-dim-\*)

**Context Key:** `BifrostContextKeyDimensions`\
**Header Pattern:** `x-bf-dim-{name}`\
**Type:** `map[string]string`\
**Required:** No

Add per-request dimensions once and have Bifrost forward them to all observability backends:

* internal logs as request metadata
* OpenTelemetry span attributes
* Prometheus custom labels when the dimension name matches a configured label
* Maxim generation and trace tags

`x-bf-dim-*` is now the canonical header prefix for runtime observability metadata.

<Tabs>
  <Tab title="Gateway (cURL)">
    ```bash theme={null}
    curl --location 'http://localhost:8080/v1/chat/completions' \
    --header 'x-bf-dim-environment: production' \
    --header 'x-bf-dim-team: engineering' \
    --header 'Content-Type: application/json' \
    --data '{
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": "Hello!"}]
    }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    dims := map[string]string{
        "environment": "production",
        "team":        "engineering",
    }
    ctx := context.Background()
    ctx = context.WithValue(ctx, schemas.BifrostContextKeyDimensions, dims)

    response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
        Provider: schemas.OpenAI,
        Model:    "gpt-4o-mini",
        Input:    messages,
    })
    ```
  </Tab>
</Tabs>

<Note>
  `x-bf-dim-*` values cannot override reserved Bifrost context keys such as request IDs or virtual keys. Also avoid sending secrets or PII in dimensions because they are propagated to observability backends.
  For `x-bf-dim-*`, reserved metric labels `path` and `method` are ignored at runtime.
</Note>

## Maxim Tags (x-bf-maxim-\*)

**Context Key:** `maxim.TagsKey`
**Header Pattern:** `x-bf-maxim-{tag-name}`
**Type:** `map[string]string`
**Required:** No

Add Maxim-specific tags to traces. Any header starting with `x-bf-maxim-` that isn't a reserved header becomes a tag.

Use `x-bf-dim-*` for tags that should also appear in logs, OpenTelemetry, and Prometheus. Use `x-bf-maxim-*` only for Maxim-specific tagging or when you need to override a same-named dimension for Maxim.

<Tabs>
  <Tab title="Gateway (cURL)">
    ```bash theme={null}
    curl --location 'http://localhost:8080/v1/chat/completions' \
    --header 'x-bf-maxim-environment: production' \
    --header 'x-bf-maxim-team: engineering' \
    --header 'Content-Type: application/json' \
    --data '{
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": "Hello!"}]
    }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    tags := map[string]string{
        "environment": "production",
        "team":        "engineering",
    }
    ctx := context.Background()
    ctx = context.WithValue(ctx, maxim.TagsKey, tags)

    response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
    Provider: schemas.OpenAI,
    Model: "gpt-4o-mini",
    Input: messages,
    })

    ```
  </Tab>
</Tabs>
