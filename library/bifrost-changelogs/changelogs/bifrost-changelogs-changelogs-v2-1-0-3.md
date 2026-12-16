---
title: "v2.1.0: ✨ Features (cont. 4)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.1.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.1.0: ✨ Features (cont. 4)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-2.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-4.md
---

# v2.1.0

> Source: https://docs.getbifrost.ai/changelogs/v2.1.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.1.0: ✨ Features (cont. 4).

## ✨ Features (cont. 4)

* MCP Connection Failure Details - GET /api/mcp/clients returns last_failure (stage, message, timestamps) and per-node node_states, OAuth tokens record a status_reason, and the server sheet shows the failure in the state badge popover plus a credential block with scopes, refresh-token presence and expiry
* Scoped Model Limits and Quota Sources - Model configs and quota budgets carry a structured SourceRef naming what governs them, GET /api/governance/model-configs accepts a comma-separated scope, quota responses tag each budget and rate limit with its source and list every contributing rate_limits entry, and read-only scopes render as view-only in the UI with scope labels on budget and rate limit cells. Provider-scoped budgets now participate in load-balancing candidate exclusion
* Plugin Config Hash Reconciliation - The plugin version field is removed from config.json, the API, Helm and docs; a leftover key is ignored. Plugin sync is now driven by a SHA-256 hash of the config entry, so a changed entry syncs automatically. Custom Go plugins can use SecretVar in their config, and a plugin's created_at survives updates
* Tracing Controls - New export_overhead_spans toggle (Helm and the Configure Tracing sheet) controls whether internal overhead spans are exported, converter work is split into finer span buckets, batch and video settlement emit spans from the async sweeper, and a Latency and Overhead Breakdown docs page explains the log detail view
* Log Level Tabs for Plugin and Routing Logs - Routing decision and plugin logs carry a level and can be filtered by it in the log detail view

## ✨ Features (cont. 5)

* UI Improvements - Custom providers whose name collides with a first-party integration prompt a switch, virtual key reveal and copy events are audited through an enterprise hook, access-profile-managed keys get a fallback creation view, sheets get a refreshed design with sticky headers, the logs page handles small screens, cached and uncached input tokens are broken down in a tooltip, and the Raw JSON tab explains when raw storage is disabled
* Helm Chart Updates - Values and schema for projects, Databricks keys, access-profile mappings, VK rotation cooldown, virtual MCPs, allow_all_providers, hidden request types and guardrail send_all_conversation_turns; the SCIM block renders as-is when enabled: false
* Baseten on Hugging Face - Baseten is discoverable as a Hugging Face inference provider (thanks [@nicolastoulemont](https://github.com/nicolastoulemont)!)
* Magic Hour in MCP Library - Magic Hour added to the MCP library (thanks [@runshouse](https://github.com/runshouse)!)
