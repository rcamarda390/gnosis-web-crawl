---
title: "v2.6.0: 🐙 Closed GitHub Issues (cont. 6)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.6.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.6.0: 🐙 Closed GitHub Issues (cont. 6)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-10.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-12.md
---

# v2.6.0

> Source: https://docs.getbifrost.ai/changelogs/v2.6.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.6.0: 🐙 Closed GitHub Issues (cont. 6).

## 🐙 Closed GitHub Issues (cont. 6)

* feat: model routers - model_routers and model_router_targets tables with config.json support, and the log-store tables and columns for phrase suggestions and routed requests
* feat: client gateways - oauth2_server_config.gateways and device-code columns on oauth2_authorize_requests for Claude Code gateway sign-in
* feat: datasheet overrides - governance_datasheet_overrides table merged over the synced datasheet, surviving upstream sync
* feat: model catalog resolves regex: key aliases
* feat: MachGen video jobs are settled and priced by the video job sweeper
* feat: openapimcp - spec size limit rises to 32 MiB by default and is configurable with mcp_openapi_max_spec_mb
* feat: warp - management reads and creates through the Bifrost MCP, with confirmation before writes, and model router search filters
* feat: MCP settings - slug_code_mode, mcp_client_metadata_url and mcp_server_max_protocol_version storage
* feat: encrypt - PBKDF2-HMAC-SHA-256 key derivation and password hashing in FIPS 140-3 mode; both formats stay readable
* feat: usage estimation settings and cost for estimated tokens
* feat: MCP log stats with cancelled counts, a latency histogram and previous-period comparison, and user, team and customer filter data
* fix: logstore - Postgres retention deletes shrink their batch on statement timeouts, and retention tables get tighter autovacuum settings
* fix: logstore - ClickHouse hybrid storage updates has_object in batches
* fix: logstore - Relay Logs filter values read the last 30 days, and MCP log team and customer filters match JSON array columns
* fix: logstore - log list previews fall back to the latest tool call or result
* fix: logstore - include stop reason in log list and session queries (thanks [@Constantine3](https://github.com/Constantine3)!)
* fix: modelcatalog - allowed_models accepts a key alias that resolves to an allowed model (thanks [@aharshit123456](https://github.com/aharshit123456)!)

## 🐙 Closed GitHub Issues (cont. 7)

* fix: modelcatalog - stored model parameters survive the URL sync (thanks [@Constantine3](https://github.com/Constantine3)!)
* fix: modelcatalog - ElevenLabs Scribe works with wildcard virtual keys
* fix: configstore - config hashes are deterministic for map fields (thanks [@rojinebrahimi](https://github.com/rojinebrahimi)!)
* fix: configstore - customer and team saves no longer rewrite their associations
* fix: jobaccounting - Seedance video settlements record output tokens
* fix: openapimcp - every tool argument gets a name clients accept
* chore: upgraded Go to 1.27.4 and core to v1.16.0

compat

0.5.7

* fix: Baseten decision models are served natively instead of through Responses emulation
* chore: upgraded Go to 1.27.4, core to v1.16.0 and framework to v1.13.0

governance

1.12.3

* feat: the Codex passthrough model list is filtered to the caller's allowed models
* feat: virtual keys are read from the xi-api-key header for ElevenLabs clients
* fix: updating the budget of a config.json virtual key no longer fails with invalid reset duration format (thanks [@High-PO](https://github.com/High-PO)!)
* fix: a team's cached virtual keys follow its new customer
* chore: upgraded Go to 1.27.4, core to v1.16.0 and framework to v1.13.0

jsonparser

1.6.18

* chore: upgraded Go to 1.27.4, core to v1.16.0 and framework to v1.13.0

logging

1.12.3

* feat: speech sessions are logged with their full input text
* feat: streamed multipart passthrough uploads are summarized with each part's content type
* fix: log previews for agent-loop requests use the latest tool call or result
* chore: upgraded Go to 1.27.4, core to v1.16.0 and framework to v1.13.0

maxim

1.7.18

* chore: upgraded Go to 1.27.4, core to v1.16.0 and framework to v1.13.0

mocker

1.6.18

* chore: upgraded Go to 1.27.4, core to v1.16.0 and framework to v1.13.0

modelcatalogresolver

1.1.18
