---
title: "Request Options"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-headers.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use Request Options."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-2.md
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/supported-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Request Options.

> Complete reference of all request options supported by Bifrost, including HTTP headers for the gateway and context keys for the Go SDK.

Bifrost provides request options that control behavior, enable features, and pass metadata. In the gateway, these are set via HTTP headers (prefixed with x-bf-). In the Go SDK, they are set via context keys. This document covers both approaches.

## Complete Reference

| Context Key | Header | Type | Description |
| - | - | - | - |
| BifrostContextKeyVirtualKey | x-bf-vk | string | Virtual key identifier for governance |
| BifrostContextKeyAPIKeyName | x-bf-api-key | string | Explicit API key name selection |
| BifrostContextKeyAPIKeyID | x-bf-api-key-id | string | Explicit API key ID selection (takes priority over name) |
| BifrostContextKeyDirectKey | x-bf-direct-key (+ Authorization / x-api-key / x-goog-api-key) | schemas.Key | Use a caller-supplied raw provider key directly, bypassing the registered key pool. On the gateway, requires allow_direct_keys server-side |
| BifrostContextKeySessionID | x-bf-session-id (falls back to coding-harness session headers) | string | Session ID for provider and key session affinity (requires KV store) |
| BifrostContextKeySessionTTL | x-bf-session-ttl | time.Duration | Session binding TTL (duration string or seconds) |
| BifrostContextKeySessionAffinity | x-bf-session-affinity | bool | Whether the session decides routing for this request: on (default) or off |
| BifrostContextKeyRequestID | x-request-id | string | Custom request ID for tracking |
| BifrostContextKeySendBackRawRequest | x-bf-send-back-raw-request | bool | Include raw provider request in the response |
| BifrostContextKeySendBackRawResponse | x-bf-send-back-raw-response | bool | Include raw provider response in the response |
| BifrostContextKeyStoreRawRequestResponse | x-bf-store-raw-request-response | bool | Persist raw request/response in log records |
| BifrostContextKeyPromptCacheAutoInject | x-bf-prompt-cache-auto-inject | bool | Per-request override of the provider's prompt_cache.auto_inject; only honored when the provider has a prompt_cache block configured |
| BifrostContextKeyDisableContentLogging | x-bf-disable-content-logging | bool | Per-request override for content logging; only honored when allow_per_request_content_storage_override is enabled in logging config |
