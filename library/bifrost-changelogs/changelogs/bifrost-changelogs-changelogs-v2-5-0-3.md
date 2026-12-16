---
title: "v2.5.0: 🐞 Fixed (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.5.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.5.0: 🐞 Fixed (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-5-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-5-0-2.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-5-0-4.md
---

# v2.5.0

> Source: https://docs.getbifrost.ai/changelogs/v2.5.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.5.0: 🐞 Fixed (cont. 1).

## 🐞 Fixed (cont. 1)

* DeepSeek V3.2 on Bedrock - Leaked DSML tags are stripped, and stopSequences is omitted for Converse models that reject it
* Databricks Safeguards - The Anthropic-only safeguards param is stripped from Databricks chat and Responses requests
* GitHub Copilot Tool Search - Tool search works without the beta header Copilot rejects
* Chat to Responses Conversion - Assistant text next to tool calls is kept
* Runware Async Output - Bifrost polls the task when a sync request turns async
* Multi-Key Stored Objects - Follow-up calls on a stored response, container or video find the key that created it instead of returning 404
* Routing Rule Fallbacks on 4xx - Routing-rule fallbacks run when the primary target returns a 4xx
* Pricing Model Names - Pricing lookups match model names case-insensitively, and Azure Model Router deployments bill the served model's tokens
* Dropped Requests Skipped Post-Hooks - Requests rejected before reaching a provider worker (full queue, shutdown, cancelled wait) run their post-hooks, and telemetry no longer counts them as upstream traffic
* ClickHouse Log Detail at Scale - Opening a single log no longer scans the whole logs table (thanks [@17jmumford](https://github.com/17jmumford)!)
* Log Retention Lag - Postgres retention runs hourly, keeps draining past a short batch, and lets one replica drain each table. ClickHouse dedupes deletes per cutoff
* Fallback Chain Banner - The banner shows only for real fallback attempts, not for session rows sharing a parent id
* Realtime and Live Logging Headers - Setup-request headers reach realtime and Live log rows
* Config-File-Only Mode Logs - The dashboard and MCP logs show in config-file-only mode
* Unmatched API Paths - Unknown /api paths return a JSON 404 instead of the dashboard shell (thanks [@pcbeingused333](https://github.com/pcbeingused333)!)
* Config Sync - Unchanged framework URLs skip the URL accessibility check, and a config.json MCP client keeps its stored id

## 🐞 Fixed (cont. 2)

* Relay Passthrough - Relays match passthrough for headers and streams
* Drop-Params Key Aliases - Supported-param lookups resolve key aliases
* Complexity Router Subagents - Complexity session state is scoped per subagent
* MCP OAuth Server - ChatGPT and other CIMD clients sign in, including documents that list grants the server does not offer (thanks [@camferguson](https://github.com/camferguson)!). A replayed authorization code revokes its grant, an expired virtual key cannot consent or refresh, a grant bound before an issuer change cannot refresh, a trailing slash in issuer_url no longer produces //, and every /mcp 401 carries WWW-Authenticate
* MCP Connections - Permanent connect errors stop retrying, invalid ca_cert_pem is refused, a failed enable stays unstable with its checker retrying, TLS and SSE header edits apply to the live client, a per-call credential refreshes once on a 401, a tool's own 401 is no longer treated as an upstream auth failure, and tls_config is kept on per-user headers clients
* MCP Tool Calls - Upstream tools are called by their exact name, a tool's error flag survives on /mcp and in Responses, every code mode call inside agent mode is logged, code mode meta tools go through governance, tool_execution_timeout applies to code mode and in-process clients, and timeout errors report the caller's deadline
* MCP Admin API - Client create, rename, reconnect, OAuth and virtual key mistakes return 400, 404 or 409 instead of 500. Unknown auth types and per-user auth on SSE and STDIO are refused, vk_configs are checked before an update applies, deleting a client reloads its virtual keys and drops its prices, and max_instructions_length is returned in the client list
