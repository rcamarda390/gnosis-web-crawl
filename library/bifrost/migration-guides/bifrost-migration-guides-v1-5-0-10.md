---
title: "Migrating to v1.5.0: Troubleshooting"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v1.5.0.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Migrating to v1.5.0: Troubleshooting."
relates_to:
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0-9.md
---

# Migrating to v1.5.0

> Source: https://docs.getbifrost.ai/migration-guides/v1.5.0.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Migrating to v1.5.0: Troubleshooting.

## Troubleshooting

All requests returning 403/blocked after upgrade

A provider key has models: [], a Virtual Key has no provider_configs, or a provider config has allowed_models: []. Check Bifrost logs - a blocked request logs which rule denied it. Fix: add "models": ["*"] on provider keys, "allowed_models": ["*"] on VK provider configs.

MCP tools not being injected / tool calls blocked

The VK needs an mcp_configs entry for the MCP client with "tools_to_execute": ["*"] (or specific tools).

API returning 400 on VK create/update

A whitelist validation failure - either mixing "*" with specific values, or duplicate values in a list.

"No keys available" or key selection errors

A provider config with key_ids omitted or [] now blocks all keys (allow_all_keys: false). Add "key_ids": ["*"].

Provider create/update errors about keys field

The keys field has been removed. Remove it from provider payloads and use /api/providers/{provider}/keys instead.

Replicate requests failing after upgrade

If you used replicate_key_config.deployments, move the mappings to the top-level aliases field and set use_deployments_endpoint: true if you were targeting the Deployments API.

Go SDK compilation errors on ModelRequested or StreamAccumulatorResult.Model

Rename to OriginalModelRequested/ResolvedModelUsed on ExtraFields, and RequestedModel/ResolvedModel on StreamAccumulatorResult.

Calls authenticating with raw provider keys started failing with auth errors

The HTTP gateway no longer extracts provider keys from Authorization / x-api-key / x-goog-api-key headers (or x-bf-bedrock-* / x-bf-azure-endpoint on the Bedrock and Azure integrations). Either issue a virtual key (sk-bf-*) per caller and have them send that, or register the provider credentials as a Bifrost-managed key and route via virtual keys. See Breaking Change 14.

Virtual Key response missing budgets field

## Troubleshooting (cont. 1)

If you are creating Virtual Keys via the API using the old singular budget field, it will be ignored. Use the new budgets array format instead. If the VK was migrated from v1.4.x, the automatic migration should have converted the existing budget. Check that the migration ran successfully on startup.

Go SDK build error: undefined: schemas.BifrostContextKeyDirectKey

The constant is removed in v1.5.0. Register the key on your Account implementation (or via POST /api/providers/{provider}/keys if you use the database-backed config store) and pin it per request with BifrostContextKeyAPIKeyID or BifrostContextKeyAPIKeyName. See Breaking Change 14 for a before/after example.
