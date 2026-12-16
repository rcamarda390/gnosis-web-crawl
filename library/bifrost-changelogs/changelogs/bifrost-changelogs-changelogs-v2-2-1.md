---
title: "v2.2.1"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.1."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1-2.md
---

# v2.2.1

> Source: https://docs.getbifrost.ai/changelogs/v2.2.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.1.

> v2.2.1 changelog - 2026-09-18

> [tab] NPX
>
> ```bash theme={null}
> npx -y @maximhq/bifrost --transport-version v2.2.1
> ```

> [tab] Docker
>
> ```bash theme={null}
> docker pull maximhq/bifrost:v2.2.1
> docker run -p 8080:8080 maximhq/bifrost:v2.2.1
> ```

Bifrost(HTTP)

2.2.1

## ✨ Features

* Virtual Key Assignees and Expanded Search - The virtual key list resolves assigned_user for every row via a single batch lookup, and VK search matches team, customer and user names in addition to key fields, so keys can be found by who owns them
* User Attribution in Prometheus Metrics - The telemetry plugin's metrics export includes user id and user name labels, so per-user usage and error rates can be graphed and alerted on directly
* Prompt Cache Breakpoints Capability - A SupportsPromptCacheBreakpoints model cap with a name-based fallback for OpenRouter gates prompt_cache_breakpoint forwarding, so OpenRouter's non-Claude models stop rejecting requests that carry it
* MCP Observed Latency - Native (observed) MCP tool-call latency from observed_latency_ms is surfaced in the logs duration column and detail sheet, kept clearly distinct from true execution time and never fabricating a synthetic start timestamp on the timeline

## 🐞 Fixed

* Resource ID Path Injection - Caller-supplied resource IDs (batch, file, video, container, response IDs, cached content names) were interpolated into outbound URL paths unvalidated; a crafted ID with ../, ?, #, percent-encoded bytes or control characters could redirect the request to an unintended upstream endpoint. A central EscapeResourceID helper validates and escapes every such ID
* Bedrock S3 SSRF - A caller-supplied s3:// file ID or s3_bucket param could control the upstream host, since S3 virtual-hosted URLs are built as https://{bucket}.{s3host}/{key}; a bucket like 127.0.0.1:PORT# opened a SigV4-signed TLS connection to a caller-chosen host. Bucket names are now validated with a DNS-compatible regex
* Caller-Forged Billing Idempotency - The billing-idempotency key was (RequestID, AttemptNumber), and RequestID may come from the caller's x-request-id header, so two unrelated requests sharing a deliberately chosen ID collided and the second was silently never charged. An internally minted BillingNonce is mixed into the key, making it unforgeable
* Abandoned Non-Streaming Request Hung Forever - The worker kept a ctx.Done() arm on an already-claimed delivery send, a regression from the #6972 delivery fix, so a non-streaming caller could hang indefinitely
* Repeated Empty Thinking Blocks - Streaming chat chunks emitted empty reasoning/message fields on every content delta, which clients rendered as repeated empty thinking blocks
