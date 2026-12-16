---
title: "Request Options: Complete Reference (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-headers.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use Request Options: Complete Reference (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-headers.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-3.md
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/supported-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Request Options: Complete Reference (cont. 1).

## Complete Reference (cont. 1)

| Context Key | Header | Type | Description |
| - | - | - | - |
| BifrostContextKeyPassthroughExtraParams | x-bf-passthrough-extra-params | bool | Enable passthrough for extra parameters |
| BifrostContextKeyExtraHeaders | x-bf-eh-* | map[string][]string | Custom headers forwarded to provider |
| BifrostContextKeyRequestHeaders | x-bf-lh-* | map[string]string | Log metadata labels (prefix stripped), stored on the request's log entry |
| BifrostContextKeySkipKeySelection | - | bool | Skip key selection process (Go SDK only) |
| BifrostContextKeyURLPath | - | string | Custom URL path appended to provider base URL (Go SDK only) |
| BifrostContextKeyUseRawRequestBody | - | bool | Use raw request body (Go SDK only, requires RawRequestBody field) |
| semanticcache.CacheKey | x-bf-cache-key | string | Custom cache key |
| semanticcache.CacheTTLKey | x-bf-cache-ttl | time.Duration | Cache TTL (duration string or seconds) |
| semanticcache.CacheThresholdKey | x-bf-cache-threshold | float64 | Similarity threshold (0.0-1.0) |
| semanticcache.CacheTypeKey | x-bf-cache-type | string | Cache type |
| semanticcache.CacheNoStoreKey | x-bf-cache-no-store | bool | Prevent caching |
| mcp-include-clients | x-bf-mcp-include-clients | []string | Filter MCP clients (comma-separated). |
| mcp-include-tools | x-bf-mcp-include-tools | []string | Filter MCP tools (clientName-toolName format, comma-separated) |
| BifrostContextKeyMCPExtraHeaders | *(any header in a client's allowed_extra_headers)* | map[string][]string | Headers forwarded to MCP servers at tool execution time, filtered per-client against allowed_extra_headers |
| maxim.TraceIDKey | x-bf-maxim-trace-id | string | Maxim trace ID |
| maxim.GenerationIDKey | x-bf-maxim-generation-id | string | Maxim generation ID |
| maxim.TagsKey | x-bf-maxim-* | map[string]string | Maxim tags (custom tag names) |

## Complete Reference (cont. 2)

| Context Key | Header | Type | Description |
| - | - | - | - |
| BifrostContextKeyDimensions | x-bf-dim-* | map[string]string | Unified per-request dimensions forwarded to logs, spans, Prometheus custom labels, Datadog metric dimensions, and Maxim tags |
| BifrostContextKey(labelName) | x-bf-prom-* | string | Deprecated Prometheus-only label headers for backward compatibility |

## Request Configuration Options

These options configure how Bifrost processes and forwards requests.

## Virtual Key

Context Key: BifrostContextKeyVirtualKey\
Header: x-bf-vk\
Type: string\
Required: Yes (when governance is enabled and enforced)

Specify the virtual key identifier for governance, routing, and access control.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-vk: sk-bf-*' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> ctx := context.Background()
> ctx = context.WithValue(ctx, schemas.BifrostContextKeyVirtualKey, "sk-bf-*")
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```

> [!NOTE]
>
> Virtual keys can also be passed via Authorization: Bearer sk-bf-*, x-api-key: sk-bf-*, x-goog-api-key: sk-bf-*, or xi-api-key: sk-bf-* headers when the value starts with the virtual key prefix.
