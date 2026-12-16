---
title: "v2.3.0: 🐙 Closed GitHub Issues (cont. 13)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐙 Closed GitHub Issues (cont. 13)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-33.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-35.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐙 Closed GitHub Issues (cont. 13).

## 🐙 Closed GitHub Issues (cont. 13)

* feat: persist agent registrations, virtual-key agent grants, push configs and push delivery outbox, and store and query agent operation and event logs
* feat: add Warp agent, read-only log/metric/governance tools, chat history and asker-scoped visibility
* feat: index completed logs for Warp semantic search with sidekiq backfill and visibility prefiltering
* feat: price live voice seconds and bind live sessions to the opening virtual key
* feat: persist cloudflare\_key\_config.account\_id on provider keys
* feat: persist injected\_tools on providers as a list of named entries
* feat: persist, validate and expose oauth\_key\_config on provider keys
* feat: add compat\_convert\_decision\_to\_responses column (default false, no backfill)
* feat: add decision-specific token rates and skip negative variable-price rates for decisions
* feat: complexity router decision classifier config with per-tier guidance criteria, shipped defaults and decision cost tracking
* feat: add framework/queue with memory, SQLite, Postgres and ClickHouse backends
* feat: add embedding\_input log column and span attributes for the new embedding input shape
* feat: replace search\_context\_cost\_per\_query with web\_search\_cost\_per\_request priced from tool\_usage.web\_search.num\_requests
* feat: price from the catalog when ignore\_provider\_cost is on, including streamed cost
* feat: add compat\_force\_reasoning\_only\_models\_to\_responses column and backfill it to true
* feat: persist vertex aws\_workload\_identity as encrypted json
* feat: accumulate shell and apply\_patch stream items
* feat: carry server\_side\_model in model capabilities
* feat: failure attributes on the root span and end-to-end ttft for streams
* feat: provider\_objects ownership table, enforce\_vk\_object\_ownership client config column and id-suffix lookups for provider jobs and objects
* feat: AllowsEveryModel on grants
* feat: require\_public\_target column on MCP clients

## 🐙 Closed GitHub Issues (cont. 14)

* feat: MCP OAuth private network allowlist with separate public-only and allowlisted transports
* feat: RevokeOAuth2GrantsBySubject for virtual key rotation
* feat: persist discovered MCP server instructions and per-client max\_instructions\_length
* feat: ReregisterDynamicClient for evicted dynamic client registrations
* feat: access profiles held by teams, business units and customers; business\_unit\_id owner on virtual keys
* feat: global proxy\_config in config.json; webhooks, skills and plugin downloads through the HTTP client factory
* feat: delete\_after\_expire on virtual keys and ListExpiredVirtualKeysForDeletion
* feat: disable\_content\_logging column on virtual keys
* feat: ttft\_timeout\_ms on routing rule targets
* feat: hide every load balancer metadata key from log filters; logs registry for downstream routing panels
* feat: team\_count on paginated customer lists
* feat: persist code mode limits in client config
* feat: support HTTPTransportResponseHeadersHook in plugin loading
* feat: add group\_sessions log filter collapsing sessions to their earliest root with session rollups
* feat: add ListSidekiqJobs and per-kind progress summarizers
* feat: add object\_storage\_exclude\_request\_types to keep chosen request types out of object storage
* feat: render raw payloads only when a connector opts in, and export the raw request and provider error body for failed requests
* feat: compute per-category request cost breakdown in the model catalog
* feat: produce trace data and plugin spans only when a connector consumes them
* feat: add above-100k-token pricing tier
* fix: use updated log retention for subsequent cleanup passes (thanks [@Constantine3](https://github.com/Constantine3)!)
* fix: transcription cost uses the provider-reported usage.cost when present, as chat already does (thanks [@hmdsefi](https://github.com/hmdsefi)!)
