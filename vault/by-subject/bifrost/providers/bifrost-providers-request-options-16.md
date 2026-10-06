---
title: "Request Options: Prometheus Options"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/request-options.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Request Options: Prometheus Options."
relates_to: ["bifrost-providers-request-options", "bifrost-providers-request-options-15"]
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/request-options.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Request Options: Prometheus Options.

## Prometheus Options

**Context Key:** `BifrostContextKey(labelName)`
**Header Pattern:** `x-bf-prom-{label-name}`
**Type:** `string`
**Required:** No

Add custom labels to Prometheus metrics. The `x-bf-prom-` prefix is stripped and the remainder becomes the label name.

This header family is deprecated. Prefer `x-bf-dim-*`, which feeds Prometheus and the other observability backends together. If both `x-bf-dim-foo` and `x-bf-prom-foo` are present, the `x-bf-dim-*` value takes precedence for Prometheus.

<Tabs>
  <Tab title="Gateway (cURL)">
    ```bash theme={null}
    curl --location 'http://localhost:8080/v1/chat/completions' \
    --header 'x-bf-prom-environment: production' \
    --header 'x-bf-prom-team: engineering' \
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
    ctx = context.WithValue(ctx, schemas.BifrostContextKey("environment"), "production")
    ctx = context.WithValue(ctx, schemas.BifrostContextKey("team"), "engineering")

    response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
    Provider: schemas.OpenAI,
    Model: "gpt-4o-mini",
    Input: messages,
    })

    ```
  </Tab>
</Tabs>

## Security Denylist

Bifrost maintains a security denylist of headers that are **never** forwarded to providers, regardless of configuration:

* `proxy-authorization`
* `cookie`
* `host`
* `content-length`
* `connection`
* `transfer-encoding`
* `x-api-key` (when used via `x-bf-eh-*`)
* `x-goog-api-key` (when used via `x-bf-eh-*`)
* `x-bf-api-key` (when used via `x-bf-eh-*`)
* `x-bf-vk` (when used via `x-bf-eh-*`)
* `x-bf-direct-key` (when used via `x-bf-eh-*`)

## Internal Context Keys

<Warning>
  These context keys are read-only and set when request is completed. **Do not set these values.**
</Warning>

The following context keys are set by Bifrost internally.

* `BifrostContextKeySelectedKeyID` - The selected provider key ID.
* `BifrostContextKeySelectedKeyName` - The selected provider key name.
* `BifrostContextKeyNumberOfRetries` - Number of retry attempts made.
* `BifrostContextKeyFallbackIndex` - Index of fallback provider used.
* `BifrostContextKeyFallbackRequestID` - Request ID for fallback attempts.
* `BifrostContextKeyStreamEndIndicator` - Indicates if stream completed.
* `BifrostContextKeyIntegrationType` - Format type of integration used.
* `BifrostContextKeyUserAgent` - User agent from request.

## Related Documentation

* **[Gateway Provider Configuration](../quickstart/gateway/provider-configuration)** - Configure providers and headers
* **[Go SDK Context Keys](../quickstart/go-sdk/context-keys)** - Programmatic context key usage
* **[Virtual Keys](../features/governance/virtual-keys)** - Virtual key usage and governance
* **[Semantic Cache](../features/semantic-caching)** - Caching configuration

```
```

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
