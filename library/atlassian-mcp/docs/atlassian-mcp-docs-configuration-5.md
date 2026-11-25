---
title: "Configuration: HTTP Hardening"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/configuration.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Configuration: HTTP Hardening."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-configuration.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-configuration-4.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-configuration-6.md
---

# Configuration

> Source: https://mcp-atlassian.soomiles.com/docs/configuration.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuration: HTTP Hardening.

## HTTP Hardening

These safeguards are useful for protecting self-hosted Server/Data Center
instances from runaway request loops. Read requests are retried a few times by
default; the other safeguards are disabled by default.

> [!WARNING]
>
> Upgrading to v0.24.0: earlier releases also used the Atlassian client
> library's built-in retry, which slept for the server's Retry-After value and
> retried without a limit. A gateway that sent Retry-After: 0 could cause an
> endless retry loop. That retry is now turned off, and the ATLASSIAN_RETRY_*
> settings below are the only retry layer. By default, read requests
> (GET/HEAD/OPTIONS) that get 429/502/503/504 or a connection error are
> retried up to 3 times with exponential backoff. When the server sends
> Retry-After, the wait honors it up to 60 seconds but is never shorter than the
> backoff (1 s, 2 s, 4 s), so Retry-After: 0 cannot cause a tight loop. Writes are not retried unless
> ATLASSIAN_RETRY_INCLUDE_WRITES=true. Other errors such as 401 and 403 are
> never retried. Set ATLASSIAN_RETRY_TOTAL=0 to turn retries off.

## HTTP Hardening (cont. 1)

| Variable | Description |
| - | - |
| ATLASSIAN_RETRY_TOTAL | Maximum retries for transient 429/502/503/504 responses and connection errors (default: 3). 0 disables retries. |
| ATLASSIAN_RETRY_BACKOFF | Retry exponential backoff factor in seconds (default: 1.0). |
| ATLASSIAN_RETRY_INCLUDE_WRITES | Also retry write methods (POST/PUT/PATCH/DELETE). Use only when writes are known to be idempotent. |
| ATLASSIAN_RETRY_IGNORE_RETRY_AFTER | Ignore the server's Retry-After header and use exponential backoff only. |
| ATLASSIAN_RETRY_MAX_RETRY_AFTER | Longest wait in seconds taken from a Retry-After header; longer values are capped (default: 60). |
| ATLASSIAN_MAX_CONCURRENT_REQUESTS | Cap for concurrent Jira and Confluence requests to each upstream site. Each site has its own cap, so a slow site does not hold back requests to another. 0 or unset disables the cap. |
| ATLASSIAN_REQUESTS_PER_SECOND | Outbound request rate limit for each upstream site. 0 or unset disables the limit. |
| ATLASSIAN_MAX_RESPONSE_BYTES | Largest Jira or Confluence response body read into memory, counted after decompression (default: 67108864, 64 MiB). A larger response fails the call. Streamed attachment downloads are not counted here; they keep the attachment size limit. 0 disables the limit. |
| ATLASSIAN_MAX_PAGINATION_LIMIT | Clamp user-supplied page sizes for high-fanout list/search calls. 0 or unset disables clamping. |
| ATLASSIAN_CIRCUIT_BREAKER_THRESHOLD | Open a circuit breaker for an upstream site after this many consecutive 429/503 responses from that site. Each site and credential has its own breaker, so one user's rate limit does not block other users of the same site. 0 or unset disables it. |
| ATLASSIAN_CIRCUIT_BREAKER_COOLDOWN | Circuit breaker cooldown in seconds before allowing a probe request (default: 30.0). |
