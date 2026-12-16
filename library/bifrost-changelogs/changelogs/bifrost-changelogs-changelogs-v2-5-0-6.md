---
title: "v2.5.0: 🐙 Closed GitHub Issues (cont. 3)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.5.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.5.0: 🐙 Closed GitHub Issues (cont. 3)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-5-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-5-0-5.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-5-0-7.md
---

# v2.5.0

> Source: https://docs.getbifrost.ai/changelogs/v2.5.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.5.0: 🐙 Closed GitHub Issues (cont. 3).

## 🐙 Closed GitHub Issues (cont. 3)

* fix: run post-hooks for requests rejected before enqueue
* fix: relays - match passthrough for headers and streams
* fix: mcp - call upstream tools by exact name, keep tool error flags, log every code mode call in agent mode, apply tool\_execution\_timeout to code mode and in-process clients, and report the caller's deadline in timeout errors
* fix: mcp - stop retrying permanent connect errors, refresh per-call credentials once on 401, keep failed enables unstable with the checker retrying, apply TLS/SSE/ping edits live, and check sooner after a failed reconnect
* fix: mcp - return 400, 404 and 409 instead of 500 for client create, rename and reconnect mistakes

Framework

1.12.0

## 🐙 Closed GitHub Issues (cont. 4)

* feat: configstore - per-user MCP discovery stores, pending\_verification flag, Anthropic workload identity column, and 12h cache write pricing columns
* feat: logstore - client\_ip (opt-in via logs_store.capture_client_ip) and user\_email columns, exported to object storage
* feat: logstore - relay log store parity with LLM logs: session and correlation ids, large payload previews
* feat: logstore - multiple values per metadata filter key
* feat: logstore - MCP round\_trip\_id column and MCP Apps use
* feat: bill containers started through server tools at the container rate and OpenAI image generation tool tokens at image rates, including on stored logs
* feat: bill each Gemini Interactions run once and count it as one request
* feat: support OpenAI prompt cache breakpoint TTL and 12h cache write pricing
* feat: config.json routing rule id is optional
* feat: complexity router confidence thresholds
* fix: ClickHouse log store looks single logs up by id without scanning the whole table, using bloom-filter skip indexes backfilled once in the background (thanks [@17jmumford](https://github.com/17jmumford)!)
* fix: Postgres retention runs hourly, keeps draining past a short batch, and lets one replica drain each table; ClickHouse dedupes deletes per cutoff
* fix: model catalog matches pricing model names case-insensitively
* fix: azure - bill the served model's tokens for a Model Router deployment behind a key alias
* fix: mcp - OAuth server revokes a replayed authorization code's grant, checks client names and slugs at create, and returns 400 when endpoint discovery fails
* fix: mcp - skip invalid library catalog entries and let a custom entry reuse a deleted entry's name
* fix: mcp - a revoke is not undone by a concurrent per-user sign-in
* fix: show dashboard and MCP logs in config-file-only mode
* fix: OAuth bootstrap URLs, webhook result\_url and discovery carry server.base\_path
* chore: upgraded core to v1.15.0

compat

0.5.4
