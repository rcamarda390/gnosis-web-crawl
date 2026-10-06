---
title: "Migrating to v1.5.0: Complete Migration Checklist"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v1.5.0.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating to v1.5.0: Complete Migration Checklist."
relates_to: ["bifrost-migration-guides-v1-5-0", "bifrost-migration-guides-v1-5-0-9", "bifrost-migration-guides-v1-5-0-11"]
---

# Migrating to v1.5.0

> Source: https://docs.getbifrost.ai/migration-guides/v1.5.0.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating to v1.5.0: Complete Migration Checklist.

## Complete Migration Checklist

<Steps>
  <Step title="Backup your database">
    Make a copy of your config store database before starting the upgrade.
  </Step>

  <Step title="Update provider key models in config.json">
    Replace `"models": []` or missing `models` fields with `"models": ["*"]` on every provider key.
  </Step>

  <Step title="Add allowed_models and key_ids to every VK provider config">
    Add `"allowed_models": ["*"]` and `"key_ids": ["*"]` to every `provider_configs` entry (or list specific values). Rename any `allowed_keys` fields to `key_ids`.
  </Step>

  <Step title="Ensure every VK has at least one provider config">
    Any Virtual Key with `"provider_configs": []` or no `provider_configs` will block all traffic.
  </Step>

  <Step title="Update tools_to_execute for MCP configs">
    Replace `"tools_to_execute": []` with `"tools_to_execute": ["*"]`. Ensure every VK that needs MCP access has at least one `mcp_configs` entry.
  </Step>

  <Step title="Migrate budget to budgets on Virtual Keys">
    Update any API integration that creates or updates Virtual Keys or provider configs to use the `budgets` array instead of the singular `budget` object. Existing budgets are migrated automatically on startup.
  </Step>

  <Step title="Handle nullable weight in API consumers">
    Update any client code that processes `weight` to accept `null` in addition to numbers.
  </Step>

  <Step title="Fix invalid WhiteList values">
    Ensure no list mixes `"*"` with specific values (e.g., `["*", "gpt-4o"]`) and no list has duplicate entries.
  </Step>

  <Step title="Migrate key management to dedicated endpoints">
    Stop sending `keys` in provider create/update payloads and stop reading `keys` from provider responses. Use `/api/providers/{provider}/keys` for all key operations.
  </Step>

## Complete Migration Checklist (cont. 1)

  <Step title="Update compat plugin config">
    Replace `enable_litellm_fallbacks` with the appropriate combination of `convert_text_to_chat`, `convert_chat_to_responses`, and `should_drop_params`.
  </Step>

  <Step title="Migrate provider deployments to aliases">
    Move deployment mappings from provider-specific `deployments` fields into the top-level `aliases` field on each key. For Replicate, set `use_deployments_endpoint: true` if you were using the deployments endpoint.
  </Step>

  <Step title="Update Go SDK references to ExtraFields.ModelRequested">
    Replace `ExtraFields.ModelRequested` with `ExtraFields.OriginalModelRequested` (and optionally read `ExtraFields.ResolvedModelUsed`). Update JSON consumers reading `"model_requested"` to use `"original_model_requested"` and `"resolved_model_used"`.
  </Step>

  <Step title="Update Go SDK references to StreamAccumulatorResult.Model">
    Replace `.Model` with `.RequestedModel` (and optionally `.ResolvedModel`) on any `StreamAccumulatorResult` usage.
  </Step>

  <Step title="Handle empty selected_key_id on terminal retry failures">
    If your code reads `selected_key_id` / `selected_key_name` from the request context or log entries to attribute failed requests, add a null/empty check and fall back to `attempt_trail` for the full per-attempt key history.
  </Step>
