---
title: "Context Keys: Context Keys Reference"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/context-keys.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Context Keys: Context Keys Reference."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-context-keys.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-context-keys-4.md
---

# Context Keys

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/context-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Context Keys: Context Keys Reference.

## Context Keys Reference

| Key | Type | Direction | Description |
| - | - | - | - |
| BifrostContextKeyVirtualKey | string | Set | Virtual key identifier for governance |
| BifrostContextKeyAPIKeyName | string | Set | Explicit API key name selection |
| BifrostContextKeyAPIKeyID | string | Set | Explicit API key ID selection (priority over name) |
| BifrostContextKeyDirectKey | schemas.Key | Set | Use a caller-supplied raw provider key directly, bypassing the key pool |
| BifrostContextKeyRequestID | string | Set | Custom request ID for tracking |
| BifrostContextKeyFallbackRequestID | string | Read | Request ID used for fallback attempt |
| BifrostContextKeySkipKeySelection | bool | Set | Skip key selection entirely |
| BifrostContextKeySessionID | string | Set | Session ID for provider and key session affinity (requires KV store) |
| BifrostContextKeySessionTTL | time.Duration | Set | TTL for session bindings (default: 1 hour) |
| BifrostContextKeySessionAffinity | bool | Set | Whether the session decides routing for the request (default: true) |
| BifrostContextKeyExtraHeaders | map[string][]string | Set | Custom headers forwarded to the provider |
| BifrostContextKeyURLPath | string | Set | Custom URL path appended to provider base URL |
| BifrostContextKeyStreamIdleTimeout | time.Duration | Set | Per-chunk idle timeout for streaming responses |
| BifrostContextKeyUseRawRequestBody | bool | Set | Send raw request body directly to provider |
| BifrostContextKeySendBackRawRequest | bool | Set | Include raw request in ExtraFields |
| BifrostContextKeySendBackRawResponse | bool | Set | Include raw provider response in ExtraFields |
| BifrostContextKeyPassthroughExtraParams | bool | Set | Merge ExtraParams directly into provider request |
| MCPContextKeyIncludeClients | []string | Set | Allowlist of MCP client names for this request |
| MCPContextKeyIncludeTools | []string | Set | Allowlist of MCP tools ("client-tool" or "client-*") |

## Context Keys Reference (cont. 1)

| Key | Type | Direction | Description |
| - | - | - | - |
| BifrostContextKeyMCPExtraHeaders | map[string][]string | Set | Extra headers forwarded to MCP servers during tool execution |
| BifrostContextKeySelectedKeyID | string | Read | ID of the key selected by Bifrost |
| BifrostContextKeySelectedKeyName | string | Read | Name of the key selected by Bifrost |
| BifrostContextKeyRequestedProvider | schemas.ModelProvider | Read | Provider the caller sent, before routing rewrote it (empty for a bare model) |
| BifrostContextKeyRequestedModel | string | Read | Model the caller sent, before routing rewrote it |
| BifrostContextKeyNumberOfRetries | int | Read | Number of retry attempts made |
| BifrostContextKeyFallbackIndex | int | Read | Current fallback index (0 = primary) |
| BifrostContextKeyStreamEndIndicator | bool | Read | Whether the stream has completed |
| BifrostContextKeyIntegrationType | string | Read | SDK integration format in use (e.g. "openai") |
| BifrostContextKeyUserAgent | string | Read | User agent of the incoming request |

## Next Steps

* [Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-provider-configuration.md) - Configure providers and keys
* [Streaming Responses](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-streaming.md) - Real-time response handling
* [Tool Calling](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-tool-calling.md) - Enable AI function calling
* [Core Features](https://docs.getbifrost.ai/features/) - Advanced Bifrost capabilities
