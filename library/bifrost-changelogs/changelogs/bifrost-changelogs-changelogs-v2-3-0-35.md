---
title: "v2.3.0: 🐙 Closed GitHub Issues (cont. 15)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐙 Closed GitHub Issues (cont. 15)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-34.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-36.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐙 Closed GitHub Issues (cont. 15).

## 🐙 Closed GitHub Issues (cont. 15)

* fix: complexity router keeps custom provider name case so its config lookup succeeds (thanks [@MohammadHijjawi97](https://github.com/MohammadHijjawi97)!)
* fix: config-driven skill updates serve the new version instead of failing on an unset LatestVersion (thanks [@ozenyunus35](https://github.com/ozenyunus35)!)
* fix: hash and merge the complexity analyzer config as written in config.json
* fix: prefer realtime catalog rates for realtime requests
* fix: parse the reasoning summary capability from the datasheet
* fix: one terminal stream event per request
* fix: responses streaming keeps the latest provider stop reason
* fix: structured tool call summaries for custom, local shell and code interpreter calls
* fix: tighter MCP OAuth2 server validation and redirect URI allowlist
* fix: enforce the private-network dial policy on every redirect hop for pricing, model-parameter, MCP library and OAuth2 fetches
* fix: match legacy plaintext lookups only against plaintext rows
* fix: redact x-bf-vk in trace request headers
* fix: move config.json virtual key and provider config limits to model config tiers (migration move\_config\_json\_vk\_limits\_to\_model\_configs)
* fix: wrap duplicate routing rule priority in ErrAlreadyExists and print the scope ID
* fix: widen OAuth2 state, scope and client\_name columns to text
* fix: wrap ErrNotFound for unknown MCP client update and delete
* fix: team, customer and business unit filters match multi-value owners on ClickHouse and SQLite
* fix: read paginated model configs through ScopedDB
* fix: count ranking rows the caller cannot name under a synthetic Other row
* fix: always set http.response.status\_code on error spans
* fix: export gen\_ai.request.tools on chat spans
* fix: guard LLM span population against concurrent trace release
* fix: dimension mismatch checks on every vector store and cosine scoring on Weaviate
* fix: make ClickHouse max\_query\_size configurable, default 16 MiB

## 🐙 Closed GitHub Issues (cont. 16)

* fix: keep millisecond precision in ClickHouse time filters and keyset cursor
* fix: truncate ClickHouse input histories to the last message in list queries (thanks [@ege-arhan](https://github.com/ege-arhan)!)
* fix: sanitize Postgres log text and JSON columns so one row cannot fail a batch, storing NUL-only values as U+FFFD
* fix: add LogStore.BatchUpdate to reconcile late responses onto existing rows
* fix: add MaintenanceGate to detect a running logstore migration
* fix: classify transient Postgres write errors
* fix: Postgres scale fixes for large logs, users and virtual keys, with runtime session timeouts and provider-object id lists bound as one parameter
* fix: run only pending migration steps on startup
* fix: begin sqlite config store transactions with an immediate write lock
* fix: keep error\_details in the database when object storage is enabled
* fix: include plugin\_logs in the object storage payload
* fix: sort missing cost and latency last
* fix: leave the cost split empty for opaque provider totals
* fix: fall back to the lowercase model name in pricing lookup
* fix: fall back to DB pricing when the datasheet URL hangs
* fix: fire the after-sync hook only on the node that ran the sync
* fix: serialize client config writers so metadata is carried forward
* fix: bound agent log filter dropdowns by the DAC dimension ceiling
* chore: upgraded core to v1.12.0

compat

0.4.0

## 🐙 Closed GitHub Issues (cont. 17)

* feat: add convert\_decision\_to\_responses setting (default off) and x-bf-compat feature; skip decision emulation for models served natively by openai, perplexity, ollama, openrouter and cloudflare
* feat: add force\_reasoning\_only\_models\_to\_responses toggle (default true)
* feat: report reasoning.mode as dropped on providers without it
* feat: implement HTTPTransportResponseHeadersHook as a no-op
* fix: hand output token and thinking budget fitting to core through BifrostContextKeyConvertParamValues so it runs per attempt
* fix: drop reasoning.summary for models that do not support it
* chore: upgraded core to v1.12.0 and framework to v1.9.0

governance

1.9.0
