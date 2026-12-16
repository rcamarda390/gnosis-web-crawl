---
title: "v2.6.0: 🐞 Fixed (cont. 3)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.6.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.6.0: 🐞 Fixed (cont. 3)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-5.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-7.md
---

# v2.6.0

> Source: https://docs.getbifrost.ai/changelogs/v2.6.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.6.0: 🐞 Fixed (cont. 3).

## 🐞 Fixed (cont. 3)

* Deterministic Config Hashes - Provider config hashes no longer change with map order, so API-added keys are not dropped on restart (thanks [@rojinebrahimi](https://github.com/rojinebrahimi)!)
* Seedance Video Tokens - Seedance video settlements record their output tokens, so logs show them and virtual key token limits count them
* Active Requests Gauge Leak - A stream cancelled before the upstream's first byte no longer leaves bifrost_active_requests raised or its log row stuck in processing
* Upstream Latency - bifrost_upstream_latency_seconds no longer includes provider queue wait, retry backoff or other plugins' hooks (thanks [@sam-klaviyo](https://github.com/sam-klaviyo)!)
  > [!NOTE]
  >
  > Dashboards built on bifrost_upstream_latency_seconds will show lower values after upgrading. Queue wait is now in bifrost_provider_queue_wait_seconds.
* Large File Uploads - Multipart uploads are streamed to temp files and on to the provider instead of being held in memory, on the Files API (OpenAI, Azure), passthrough routes and transport plugins. Body size limits and their 413 still apply
* Virtual Key Budgets - Updating the budget of a config.json virtual key no longer fails with invalid reset duration format (thanks [@High-PO](https://github.com/High-PO)!). Moving a quarterly budget to another window, or updating a team's or customer's rate-limit maximum alone, no longer fails with a 500, and a budget window added with Reset Usage starts at zero
* Team and Customer Saves - Saving a customer or team no longer rewrites its teams, virtual keys or customer, and a team's virtual keys are charged to its new customer right after the change
* Duplicate Provider Configs - A virtual key naming the same provider twice is refused with a 400
* MCP OAuth Consent - The consent page no longer gets stuck when an expired SSO session is refreshed mid-flow, and abandoned client registrations are kept long enough for clients to retry

## 🐞 Fixed (cont. 4)

* OAuth Grant Expiry - The OAuth Grants page uses the configured access token TTL
* OpenAPI MCP Tool Arguments - OpenAPI-derived MCP tools give every argument a name clients accept, so they are no longer dropped
* A2A Agents - Valid A2A v1 agent cards register, native HTTP+JSON errors are preserved, and Agent Logs show Task artifacts and history
* Log Retention on Postgres - Retention deletes shrink their batch when they hit the statement timeout instead of failing on the same rows every pass, and retention tables get tighter autovacuum settings so they stop growing between vacuums
* ClickHouse Hybrid Storage - Object uploads update has_object in batches, which stops memory growth and dropped uploads
* Log Filters - Relay Logs filter values are read from the last 30 days, and MCP log team and customer filters match calls recorded under several of them
* Encoded Request Paths - Transport plugins see the raw encoded path, so an encoded traversal cannot disguise the route
* Plugin Downloads - URL-based plugins download only from hosts listed in BIFROST_PLUGIN_URL_ALLOWLIST, checked on every redirect
  > [!WARNING]
  >
  > The allowlist is empty by default, so no plugin URL is fetched until its host is listed. Set BIFROST_PLUGIN_URL_ALLOWLIST (comma-separated hosts, *.example.com or *) before upgrading if you load plugins from a URL.
* Dashboard - Log headers and the date picker fit on mobile, the upgrading screen appears only when the server confirms a chunk is gone, and the datasheet editor hides entries without a provider

## 🔧 Maintenance

* Dependency Upgrades - brotli 1.2.8, A2A SDK 2.8.0 and Dependabot updates

## 🗄️ Database Migrations

> [!WARNING]
>
> This release adds columns to the logs table (logs_add_model_routing_columns) and the agent_logs table (agent_logs_add_caller_correlation_id_column). Bifrost handles concurrent access on the application side, but on large log tables the change still takes locks and adds load. Deploy during a low-traffic window.
