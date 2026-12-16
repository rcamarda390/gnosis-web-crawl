---
title: "v2.3.1: 🐞 Fixed"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.1: 🐞 Fixed."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1-2.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1-4.md
---

# v2.3.1

> Source: https://docs.getbifrost.ai/changelogs/v2.3.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.1: 🐞 Fixed.

## 🐞 Fixed

* Go Module Path - The transports module is now published as github.com/maximhq/bifrost/transports/v2, so go get resolves the v2.x tags
  > [!NOTE]
  >
  > Go code that imports github.com/maximhq/bifrost/transports/bifrost-http/... must switch to github.com/maximhq/bifrost/transports/v2/bifrost-http/....
* Explicit Public URLs for Agent Gateway and Skills - Bifrost no longer builds agent-card endpoints or skills marketplace clone URLs from the incoming Host header, which a caller controls. These URLs come only from the configured public URL; an existing mcp_external_client_url is copied to the new skills_external_client_url on upgrade when it is a public URL. The MCP settings page also requires an Issuer URL in OAuth and Both modes
  > [!WARNING]
  >
  > If your Agent Gateway or skills marketplace relied on the request host, set the public URL explicitly before upgrading, or clients receive no usable agent-card endpoint.
* Agent Gateway Destination Permissions - Card discovery, OAuth and JSON-RPC, REST and gRPC runtime connections (including through a proxy) only reach approved destinations and only forward credentials to permitted origins, per agent credential_origins and require_public_target. The unused tenant and extension_uris registration options are removed
* A2A Idle Goroutine Leak - The A2A push relay no longer leaks one goroutine every 3 seconds (about 1,200 per hour on v2.3.0, until OOM), and ClickHouse no longer issues a heavyweight agent_logs mutation every minute when no rows match
* Calendar-Aligned Reset Windows - Calendar-aligned budgets and rate limits honour the duration multiplier, so a 7d budget no longer resets daily and a 2w limit no longer resets weekly

## 🐞 Fixed (cont. 1)

* Agent OAuth Cache and ClickHouse Contention - The Agent Gateway OAuth token and fingerprint caches are bounded at 5,000 entries (about 12 MB) with expired entries evicted first, and a failed token fetch drops its stale entry. ClickHouse agent-log correlation no longer loads large payload columns or rewrites complete rows, so large A2A responses no longer back up the logging queue
* Request Body Memory Retention - Pooled keep-alive connections no longer keep their largest-ever request-body buffer, which made per-pod memory ratchet up with large LLM payloads. Buffers above server.body_buffer_pool_limit_bytes (default 4 MiB) are released after each request; larger bodies are still accepted up to max_request_body_size_mb. Set a negative value to restore the previous behaviour. Async jobs (x-bf-async) that forward the raw body now copy it instead of reading a buffer the next request can overwrite
* Oversized Request Bodies - A body above client_config.max_request_body_size_mb returns 413 with request_too_large and the configured limit, and logs a warning, instead of a generic 400 Error when parsing request
* Rolling Upgrade Migrations - Postgres migrations wait for a live CREATE INDEX CONCURRENTLY from a killed pod instead of dropping it, logstore upgrade migrations no longer stall behind long queries on old replicas, and the Helm chart adds a configurable startupProbe
* OpenAI-Compatible xhigh Reasoning Effort - reasoning_effort: "xhigh" is forwarded to vLLM, Ollama, SGL and custom OpenAI-compatible providers instead of being rewritten to high (thanks [@pranavthakur0-0](https://github.com/pranavthakur0-0)!)
