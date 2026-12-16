---
title: "Request Options: Prompt Cache Auto-Inject"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-headers.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use Request Options: Prompt Cache Auto-Inject."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-headers.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-9.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-11.md
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/supported-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Request Options: Prompt Cache Auto-Inject.

## Prompt Cache Auto-Inject

Context Key: BifrostContextKeyPromptCacheAutoInject
Header: x-bf-prompt-cache-auto-inject
Type: bool (header values: "true" or "false")
Required: No

Flip the provider's prompt_cache.auto_inject setting for this request only. Send "true" to inject a cache breakpoint on a request to a provider that has it off, or "false" to leave a request untouched when the provider has it on. The model capability gate still applies, so a marker is never forced onto a model that cannot use one.

> [!NOTE]
>
> The override only takes effect on a provider that already has a prompt_cache block configured. A provider with no block has expressed no opinion, and a request header cannot spend a cache marker on the operator's behalf. Configure "prompt_cache": {"auto_inject": false} on the provider if you want callers to opt in per request. Only auto_inject is overridable; the TTL and injection points stay a config-level decision. See [Prompt caching](by-subject/bifrost/features/bifrost-features-prompt-caching.md).

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-prompt-cache-auto-inject: true' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "anthropic/claude-sonnet-4-5",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> ctx := context.Background()
> ctx = context.WithValue(ctx, schemas.BifrostContextKeyPromptCacheAutoInject, true)
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> 	Provider: schemas.Anthropic,
> 	Model:    "claude-sonnet-4-5",
> 	Input:    messages,
> })
> ```

## Disable Content Logging (Per-Request)

Context Key: BifrostContextKeyDisableContentLogging
Header: x-bf-disable-content-logging
Type: bool (header values: "true" or "false")
Required: No

Override the logging plugin's global disable_content_logging config for a single request. When set to true, messages, parameters, tool arguments, tool results, and raw provider bytes are omitted from the log record for that request. When set to false, content (and raw bytes, if x-bf-store-raw-request-response is also enabled) is recorded even if the global toggle is off.

This is useful when you need to suppress sensitive data (e.g. PII, credentials) for specific requests while keeping content logging enabled globally - or, conversely, to opt a single request into full content+raw capture while content logging is globally disabled.

> [!WARNING]
>
> Per-request overrides are disabled by default. You must first enable allow_per_request_content_storage_override in your logging configuration (or in the UI under Logs Settings) before this header or context key has any effect. When the toggle is off, this value is ignored and the client disable_content_logging setting, overridden by the virtual key's own disable_content_logging and then by the project's when they have one, is authoritative.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> # Suppress content for this request only
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-disable-content-logging: true' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Sensitive data here"}]
> }'
> ```
