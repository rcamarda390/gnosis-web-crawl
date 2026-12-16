---
title: "v2.3.0: 🐞 Fixed (cont. 15)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐞 Fixed (cont. 15)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-22.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-24.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐞 Fixed (cont. 15).

## 🐞 Fixed (cont. 15)

* Plugin Logs in Object Storage Exports - Plugin logs (guardrail decisions and similar) are now included in the payload uploaded to object storage and restored on read
* Log Retention Without Restart - Saving log_retention_days now updates the running log cleaner immediately (thanks [@Constantine3](https://github.com/Constantine3)!)
* Cost and Latency Sorting - Sorting logs and MCP logs by cost or latency now puts rows with no value (failed requests) last in both directions on Postgres and SQLite
* Opaque Provider Cost - When a provider reports only a total cost, the log cost breakdown no longer shows the whole amount as input cost
* Pricing for Mixed-Case Model Names - Pricing lookups retry with the lowercase model name, so deployments like Azure DeepSeek-V4.1-Flash are priced from a lowercase datasheet entry
* Pricing Sync Falls Back to the Database - POST /api/pricing/force-sync no longer returns 500 when the pricing URL hangs; the fetch timeout (60s pricing, 45s model parameters) covers only the fetch and its retries, and stored pricing is used after it. Logs now name the URL that failed
* Model Catalog Sync in Clusters - Only the node that actually synced pricing broadcasts a reload, instead of every node every cycle
* Clearing Pricing URLs - PUT /api/config with an empty pricing_url or model_parameters_url resets it to the default datasheet URL instead of failing
* Dashboard Metadata Across Restarts - Client metadata such as onboarding_dismissed is no longer lost when config writes overlap at boot or across replicas
* Config-Driven Skill Updates - Updating an existing skill from config.json no longer fails with serving version "" ... has no version row (thanks [@ozenyunus35](https://github.com/ozenyunus35)!)
* Semantic Cache Request Families - Cache entries are isolated by request family, so a /v1/chat/completions entry is no longer served to a /v1/responses caller with the same cache key (thanks [@Atharva-Kanherkar](https://github.com/Atharva-Kanherkar)!)

## 🐞 Fixed (cont. 16)

* Semantic Cache Write Race - The semantic cache now serializes the response before its post-hook returns, so the cached entry matches the response at hook time instead of racing core's later cleanup of raw request and response fields
* Semantic Cache Vector Store Consistency - Embedding dimension changes are refused on every vector store (not only Redis and Qdrant), and a failed update restores the previous config. The plugins API validates semantic_cache configs like config.json does. Embedding failures store an exact-match entry instead of skipping the write, clear-by-key percent-decodes the key (bad encoding returns 400), clearing a missing cache_id succeeds on Redis, and x-bf-cache-no-store is case-insensitive
* Prometheus Settings Form - One Save and Reset now covers both Pull and Push tabs, and the Overhead breakdown and User labels toggles are visible on both
* Zero Reasoning Max Tokens in Logs - A reasoning max tokens value of 0 now renders in the log view (thanks [@G-XD](https://github.com/G-XD)!)
* Live Polling from an Absolute Range - Turning on Live polling while viewing an absolute time range now switches to a relative period instead of re-fetching the same rows forever, and polling pauses correctly for tabs opened in the background
