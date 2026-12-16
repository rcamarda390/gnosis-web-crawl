---
title: "v2.2.1: 🐙 Closed GitHub Issues (cont. 21)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.1: 🐙 Closed GitHub Issues (cont. 21)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1-13.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1-15.md
---

# v2.2.1

> Source: https://docs.getbifrost.ai/changelogs/v2.2.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.1: 🐙 Closed GitHub Issues (cont. 21).

## 🐙 Closed GitHub Issues (cont. 21)

* fix: virtual key rate limits and budgets created via the config.json standalone-limits flow and later edited through the UI no longer produce duplicate, conflicting ownership records; migration migrate_vk_standalone_limits_to_model_configs consolidates ownership into VK-scoped model configs, preserving usage counters, and the write paths stop creating the divergent rows
* feat: virtual key listing batch-resolves assignees (assigned_user) instead of resolving per row, and VK search matches team and customer names in addition to key fields
* chore: OTEL dependency updates
* fix: Responses API requests emit gen_ai.response.finish_reason / gen_ai.response.finish_reasons on the OTEL llm.call span. PopulateResponsesResponseAttributes never copied the top-level stop_reason into the span attributes, so refusals on /v1/responses were invisible to OTEL consumers even though the stop reason reached the Logs DB; it now emits finish_reasons like the chat path and the tracer derives the singular key from it
* feat: model allow and block lists accept regex: entries. The provider-key aggregate keeps an exact name next to a pattern that also covers it, the catalog allow check tries a pattern against the bare name and provider/model, and listings skip pattern entries

## 🐙 Closed GitHub Issues (cont. 22)

* fix: ClickHouse log store deletes no longer run as heavyweight ALTER TABLE ... DELETE mutations. The retention cleaner issued one such mutation per 100 rows, each rewriting the whole current-month part, and the once-a-minute stale-processing sweeps issued one per table unconditionally, filling replica disks in minutes. Every delete on the ClickHouse store (retention sweep, Flush/FlushMCPToolLogs, UI log deletes, async job and webhook delivery expiry) is now a single lightweight DELETE FROM ... WHERE per run, skipped entirely when nothing matches. The table TTL derived from logs_store.retention_days is now reconciled on every startup with MODIFY TTL (metadata only), so changing the value reaches existing tables; 0 leaves an existing TTL untouched
* feat: access profiles and governance projects reference Virtual MCPs through virtual_mcp_name, so config files are portable across environments instead of carrying database-assigned integer IDs. Names resolve to stored records on startup and a name that matches nothing is refused; virtual_mcp_id is deprecated, still accepted, and wins when both are set. mcp_configs ({ mcp_client_id, tools_to_execute }) replaces the mcp_servers and mcp_tool_overrides include-exclude model with a single allowlist, where ["*"] grants all tools including future ones, [] grants none, and a named list grants only those; the old keys are deprecated, still accepted, and folded into the new shape at load time
