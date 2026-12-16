---
title: "v2.3.1: 🗄️ Database Migrations (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.1: 🗄️ Database Migrations (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1-5.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1-7.md
---

# v2.3.1

> Source: https://docs.getbifrost.ai/changelogs/v2.3.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.1: 🗄️ Database Migrations (cont. 2).

## 🗄️ Database Migrations (cont. 2)

* add\_rss\_feeds\_table - Creates rss_feeds and seeds the built-in feeds. Non-reversible: dropping it would delete custom feeds, their logos and every built-in enabled choice. Additive.
* add\_rss\_feeds\_icon\_url\_column - Adds icon_url to rss_feeds tables created before it existed. Non-reversible: dropping it would delete every custom feed logo. Additive.
* logs\_add\_matview\_refresh\_state\_table - Creates matview_refresh_state to record when each materialized view last refreshed across the cluster. Reversible: rollback drops the table.
* logs\_add\_is\_passthrough\_column - Adds is_passthrough to logs. Rollback is a no-op and leaves the column in place. Additive.

## 🐙 Closed GitHub Issues

* [#3440](https://github.com/maximhq/bifrost/issues/3440) - \[Feature]: Add nodeSelector support for all workloads managed by Helm Chart
* [#6193](https://github.com/maximhq/bifrost/issues/6193) - \[Bug]: Cannot pass xhigh reasoning effort to vLLM provider
* [#6499](https://github.com/maximhq/bifrost/issues/6499) - \[Feature]: Add "today" "this week" "this month" to date filter
* [#7763](https://github.com/maximhq/bifrost/issues/7763) - All /mcp/<slug> endpoints return 403 access\_denied on v2.1.1-enterprise (silent optional-interface assertion failure)
* [#7933](https://github.com/maximhq/bifrost/issues/7933) - \[Feature]: Custom metadata on virtual keys (API, UI, and spend filtering)
* [#8078](https://github.com/maximhq/bifrost/issues/8078) - \[Bug]: Anthropic endpoint converts a client tool\_use named web\_search/web\_fetch into a server tool call, orphaning its tool\_result (Bedrock 400)
* [#8324](https://github.com/maximhq/bifrost/issues/8324) - \[bug]: Model catalog rounds per-1M token prices to 2 decimals, so $0.075 shows as $0.08 and $0.0004 as $0.00
* [#8359](https://github.com/maximhq/bifrost/issues/8359) - \[Bug]: ClickHouse store still issues a heavyweight mutation on agent\_logs every minute
* [#8361](https://github.com/maximhq/bifrost/issues/8361) - \[Bug]: /anthropic/v1/messages to OpenAI gpt-5.4+ fails with 400 when tools have defer\_loading but no tool\_search tool
* [#8383](https://github.com/maximhq/bifrost/issues/8383) - \[Bug]: calendar\_aligned budgets and rate limits silently ignore the numeric part of reset\_duration (7d resets daily)
* [#8500](https://github.com/maximhq/bifrost/issues/8500) - \[Bug]: Keyless provider with residual disabled keys never discovers models - key CRUD blocked, deadlock
* [#8541](https://github.com/maximhq/bifrost/issues/8541) - \[Bug]: Bedrock: top-level cache\_control is silently dropped, automatic caching never creates a cache point

## 🐙 Closed GitHub Issues (cont. 1)

* [#8548](https://github.com/maximhq/bifrost/issues/8548) - \[Bug]: MCP Library "Installed" badge only checks the first 100 clients and only matches by URL or name
* [#8554](https://github.com/maximhq/bifrost/issues/8554) - \[Bug]: Bedrock Converse cache points no longer limit gpt-5.6 caching to the system prompt in v2.3.0, and prompt\_cache\_options cannot be sent on this route
* [#8568](https://github.com/maximhq/bifrost/issues/8568) - \[Bug]: Empty tool message breaks requests to Responses API models
* [#8590](https://github.com/maximhq/bifrost/issues/8590) - \[Bug]: goroutine count climbs \~1,200/hour on v2.3.0 until OOM, even at low traffic
* [#8616](https://github.com/maximhq/bifrost/issues/8616) - \[Bug]: Responses API configuration\_update input items drop the reasoning field
* [#8684](https://github.com/maximhq/bifrost/issues/8684) - \[Bug]: Gemini and Vertex batch results ignore thinking tokens (thoughtsTokenCount), so batch cost, budgets and totals are understated
* [#8709](https://github.com/maximhq/bifrost/issues/8709) - A2A push relay leaks one goroutine every 3s: gateContext result is never cancelled (v2.3.0)

Core

1.13.0
