---
title: "v2.5.0: 🐞 Fixed (cont. 3)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.5.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.5.0: 🐞 Fixed (cont. 3)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-5-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-5-0-3.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-5-0-5.md
---

# v2.5.0

> Source: https://docs.getbifrost.ai/changelogs/v2.5.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.5.0: 🐞 Fixed (cont. 3).

## 🐞 Fixed (cont. 3)

* MCP Per-User Auth - A revoke is not undone by a sign-in finishing during it, pending OAuth flows can be revoked from the sessions list, per-user headers keep their sample values as the admin credential, a stored OpenAPI credential cannot fill a caller-supplied header, and sign-in prompts no longer create MCP log rows
* MCP Library - Invalid catalog entries are skipped, permanent fetch errors stop retrying, and a custom entry can reuse a deleted entry's name

## 🗄️ Database Migrations

* add\_anthropic\_workload\_identity\_column - Adds config_keys.anthropic_workload_identity_json. Non-reversible: dropping it would delete every Anthropic key's workload identity config. Additive, so older binaries ignore it
* add\_mcp\_per\_user\_discoveries - Adds config_mcp_clients.per_user_discovery and the mcp_per_user_discoveries table with its indexes. Reversible: drops the indexes, table and column
* add\_mcp\_client\_pending\_verification\_column - Adds config_mcp_clients.pending_verification and backfills it to true for OAuth and per-user clients still awaiting verification. Reversible: drops the column
* add\_cache\_creation\_above\_12hr\_pricing\_columns - Adds eight 12h cache write pricing columns. Reversible: drops them
* mcp\_tool\_logs\_add\_round\_trip\_id\_column, logs\_add\_client\_ip\_column, logs\_add\_user\_email\_column - Add round_trip_id, client_ip and user_email to the log tables. Reversible only while the columns are empty: rollback is refused once any row holds a value
* relay\_logs\_add\_session\_id, relay\_logs\_add\_correlation\_columns, relay\_logs\_add\_large\_payload\_response - Add session, correlation and preview columns to relay logs. Non-reversible: dropping them would lose recorded relay data
  > [!NOTE]
  >
  > ClickHouse log stores add bloom-filter skip indexes on id and parent_request_id and backfill them once with a background MATERIALIZE INDEX. Startup does not wait for it.

## 🐙 Closed GitHub Issues

* [#3261](https://github.com/maximhq/bifrost/issues/3261) - Routing-rule fallbacks not invoked when primary target returns 4xx (chat completions)
* [#6764](https://github.com/maximhq/bifrost/issues/6764) - Dashboard UI full multi-language i18n (i18next, 11 locales)
* [#8037](https://github.com/maximhq/bifrost/issues/8037) - OpenAPI spec omits the 100-row clamp and default of 25 on paginated list endpoints
* [#8712](https://github.com/maximhq/bifrost/issues/8712) - Message-level cache\_control on chat messages is dropped, so Anthropic prompt caching never triggers
* [#8749](https://github.com/maximhq/bifrost/issues/8749) - Custom OpenAI-compatible provider responses drop prompt\_tokens/completion\_tokens - only total\_tokens survives
* [#8849](https://github.com/maximhq/bifrost/issues/8849) - Anthropic route: a text document with empty data loses source.type, upstream 400
* [#9150](https://github.com/maximhq/bifrost/issues/9150) - Anthropic /v1/messages overrides the client's explicit web\_search version, implicitly enabling code\_execution
* [#9316](https://github.com/maximhq/bifrost/issues/9316) - ClickHouse logs store: single-log detail scans the whole logs table, so the log drawer never loads
* [#9318](https://github.com/maximhq/bifrost/issues/9318) - Anthropic Responses converter forwards empty text blocks, upstream rejects with 400
* [#9324](https://github.com/maximhq/bifrost/issues/9324) - Persist message-type filter selection in the chat UI
* [#9490](https://github.com/maximhq/bifrost/issues/9490) - Claude Haiku 5.5 behind a custom Anthropic-base provider: reasoning effort is dropped and temperature is forwarded

Core

1.15.0
