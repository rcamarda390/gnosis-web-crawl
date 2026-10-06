---
title: "Migrating to Enterprise v1.4.0"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/migration-guides/v1.4.0.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating to Enterprise v1.4.0."
relates_to: ["bifrost-enterprise-migration-guides-v1-4-0-2"]
---

# Migrating to Enterprise v1.4.0

> Source: https://docs.getbifrost.ai/enterprise/migration-guides/v1.4.0.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating to Enterprise v1.4.0.

> Breaking changes and migration instructions for the Enterprise v1.4.0 release

Enterprise v1.4.0 is a major release built on top of OSS v1.5.0. It inherits every breaking change from the v1.5.0 release plus a handful of enterprise-specific changes around the cluster transport, OIDC group enrichment, and the Helm chart layout. This page walks through both layers and gives you a single migration checklist.

<Warning>
  **Make a database backup before upgrading.** Automatic database migrations run on startup and are not revertible. A backup is the only way to restore a previous state if anything goes wrong. A database successfully migrated to Enterprise v1.4.0 cannot be used to run a previous Enterprise version.
</Warning>

***

## Inherited OSS v1.5.0 Breaking Changes

Enterprise v1.4.0 ships with the full v1.5.0 OSS base, so every breaking change from that release applies. The largest are summarized below; see the [OSS v1.5.0 Migration Guide](/migration-guides/v1.5.0) for full before/after examples and per-field details.

## Inherited OSS v1.5.0 Breaking Changes (cont. 1)

| OSS # | Change | What you must do |
| - | - | - |
| 1 | **Empty array now means "deny all"** | Replace `[]` with `["*"]` on every `models`, `allowed_models`, `key_ids`, and `tools_to_execute` field |
| 2 | **`allowed_keys` renamed to `key_ids`** | Rename in `config.json` and any REST API consumers; no automatic database migration |
| 3 | **VK `provider_configs: []` is deny-by-default** | Add at least one provider config per Virtual Key |
| 4 | **WhiteList validation** | Lists cannot mix `["*"]` with specific values, and cannot contain duplicates |
| 5 | **`weight` is now nullable** | Update API consumers to handle `null` |
| 6 | **VK `budget` changed to multi-budget `budgets`** | Update API integrations from singular `"budget": {...}` to `"budgets": [{...}]` on Virtual Keys and provider configs; existing budgets are migrated automatically |
| 7 | **Provider Keys API separated** | Stop sending `keys` in provider create/update payloads; use `/api/providers/{provider}/keys` |
| 8 | **Compat plugin restructured** | Replace `enable_litellm_fallbacks` with `convert_text_to_chat`, `convert_chat_to_responses`, `should_drop_params` |
| 9 | **Replicate image edits removed from generations endpoint** | Switch image editing calls from `/v1/images/generations` to `/v1/images/edits` on Replicate |
| 10 | **Provider `deployments` removed** | Move Azure/Bedrock/Vertex/Replicate `deployments` maps into the top-level `aliases` field |
| 11 | **Go SDK `ExtraFields.ModelRequested` renamed** | Replace with `OriginalModelRequested` and `ResolvedModelUsed` |
| 12 | **Go SDK `StreamAccumulatorResult.Model` renamed** | Replace with `RequestedModel` and `ResolvedModel` |
| 13 | **`selected_key_id` cleared on terminal retry failures** | Read `attempt_trail` for failure attribution |

## Inherited OSS v1.5.0 Breaking Changes (cont. 2)

| OSS # | Change | What you must do |
| - | - | - |
| 14 | **Direct Key Bypass removed (HTTP + Go SDK)** | Drop `allow_direct_keys` from `config.json`; migrate header-passed provider keys to Bifrost-managed keys + virtual keys; replace any Go SDK usage of `BifrostContextKeyDirectKey` with `BifrostContextKeyAPIKeyID` / `BifrostContextKeyAPIKeyName` |

The automatic database migration on startup converts existing records to the new semantics. Only `config.json` and any REST API integrations need manual updates.

***
