---
title: "v2.1.0: ✨ Features"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.1.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.1.0: ✨ Features."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-11.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-13.md
---

# v2.1.0

> Source: https://docs.getbifrost.ai/changelogs/v2.1.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.1.0: ✨ Features.

## ✨ Features

* Virtual Key Rotation Grace Period - New rotation-state columns on governance_virtual_keys (previous_value, previous_value_hash, previous_value_expires_at, rotated_at) with encryption support, plus a vk_rotation_cooldown client config setting (duration string, default 0 = immediate flip) controlling how long a rotated-out key value keeps authenticating.
* feat: persist provider prompt_cache configuration (new prompt_cache_json column and migration), including on the read path cluster peers use to reload after a config broadcast
* feat: add scheduled automatic virtual key rotation on access profiles via auto_rotation_interval
* feat: add the project governance dimension to log tables, filters, histograms, rankings and matviews with project_ids and project dimension support
* feat: add virtual MCP tables, CRUD, endpoint slugs for MCP clients and virtual key assignments
* feat: persist Databricks key config with DB columns, encryption, redaction, validation and merge support, and register Databricks in the pricing catalog
* feat: persist GitHub Copilot app credentials with encryption and redaction
* feat: add grants package for per-request identity, access and limits and wire grant creation into governance
* feat: add allow_all_providers to virtual keys with a hash backfill migration and VirtualKeyPruneGuard
* feat: replace framework/batchaccounting with framework/jobaccounting, generalise batch_jobs into a provider job table with kind and params, settle video jobs at completion, and add resolution-banded video pricing columns
  > [!WARNING]
  >
  > TableBatchJob is now TableProviderJob and the JobStore, SweepStore, AggregateLogEmitter and UsageReporter interfaces are renamed. Go consumers of the accounting package must update.
* feat: add semantic complexity routing config wire, migrations, vector stores with the chromem backend, LLM classifier fallback, session-aware routing, warm coordination and generation reclamation, and complexity_* plus session_id log columns

## ✨ Features (cont. 1)

* feat: add request_id exact lookup, compare_to_previous on stats, served_model, tool_call_names, and hidden_request_types visibility filtering to the log store
* feat: add cross-endpoint GET /api/webhooks/deliveries search with filter indexes
* feat: record MCPConnectionFailure and OAuth token status_reason
* feat: replace user-scoped model configs with ExtraScopedIDsResolver, add structured SourceRef on model configs and quota budgets, multi-scope filtering, ScopedModelLimits, and list every contributing rate limit in quota responses
* feat: remove the plugin version field and reconcile plugins by config hash, support SecretVar in native plugin config, and preserve plugin created_at
* feat: add native raw request redaction and RawStreamTextCodec support
* feat: add compat_azure_deepseek client config column
* feat: wire tracing into async job settlement
* fix: emit billed usage token and cost attributes on failed requests (thanks [@vdemonchy](https://github.com/vdemonchy)!)
* fix: preserve created_at across config sync and updates for budgets, rate limits, teams, customers, model configs, pricing overrides and routing rules
* fix: encrypt rows one per transaction with cursor pagination and concurrent vault writes to prevent deadlocks and boot hangs
* fix: drop legacy FK constraints on oauth_user_tokens and oauth_user_sessions that blocked MCP client deletion, and resolve the MCP client ID before vault hooks run
* fix: delete stale routing rules inside the merge transaction and honour the row-visibility query scope on rule reads
* fix: handle hex value fields and remove the score filter in the Redis vector store
* fix: make filter data search case-insensitive across SQLite, Postgres and ClickHouse
* fix: scope prompt child reads and writes to their parent prompt
* fix: honour allowed_models: ["*"] when the live list-models store is empty for a provider
* fix: patch fasthttp to remove races when closing streaming calls

compat

0.2.1
