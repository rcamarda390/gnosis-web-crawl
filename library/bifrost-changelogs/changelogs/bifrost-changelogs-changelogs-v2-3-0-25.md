---
title: "v2.3.0: Config store: data moves and backfills"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: Config store: data moves and backfills."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-24.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-26.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: Config store: data moves and backfills.

## Config store: data moves and backfills

* move\_config\_json\_vk\_limits\_to\_model\_configs - Moves budgets and rate limits that a virtual key or a virtual key provider config owned directly onto all-models model configs, creating those configs when needed. Non-reversible: the original owner is not recorded. What changes: while the rollout runs, pods still on 2.2.6 no longer see these limits on the virtual key or provider config, so they stop enforcing them until they are replaced. What to do: upgrade all pods in one short window, or scale down to one pod for the upgrade, if enforcing those limits during the rollout matters.
* backfill\_compat\_force\_reasoning\_only\_models\_to\_responses - Sets compat_force_reasoning_only_models_to_responses to true on every existing client config row. Non-reversible: the rollback does nothing. What changes: chat requests with tools to models that cannot reason with tool calls are routed to the Responses API on existing deployments after the upgrade. What to do: to keep the 2.2.6 behaviour, set client.compat.force_reasoning_only_models_to_responses: false in config.json (UI: Settings, Compatibility) after upgrading.
* move\_pricing\_override\_search\_context\_to\_web\_search - Renames the search_context_cost_per_query key to web_search_cost_per_request inside saved pricing overrides. Non-reversible: no rollback. What changes: pods still on 2.2.6 do not see the old key in overrides during the rollout. What to do: rename search_context_cost_per_query to web_search_cost_per_request in any pricing override you keep in config.json.
* add\_web\_search\_cost\_per\_request\_column - Adds model_pricing.web_search_cost_per_request and copies existing search_context_cost_per_query rates into it. Reversible: drops the column.
* add\_batch\_jobs\_due\_index - Clears next_check_at on settled and unpriceable batch jobs (in batches of 10,000), then builds the partial index idx_batch_jobs_due concurrently. Non-reversible: cleared values cannot be restored.

## Config store: data moves and backfills (cont. 1)

* add\_client\_config\_enforce\_vk\_object\_ownership\_column - Adds config_client.enforce_vk_object_ownership with default true and sets existing rows to true. Reversible: drops the column. What changes: files, batches, containers and cached content created through a virtual key can only be read, listed or deleted through that same virtual key. What to do: set client.enforce_vk_object_ownership: false in config.json (UI toggle under virtual key settings) if clients share provider objects across virtual keys.

## Config store: unique indexes on existing data

* add\_value\_hash\_and\_token\_hash\_indexes - Sets empty governance_virtual_keys.value_hash and sessions.token_hash values to NULL in batches of 10,000, then builds UNIQUE indexes on both concurrently. If duplicates already exist, it builds a non-unique index and logs a warning instead of failing. Non-reversible.
* make\_mcp\_oauth\_flows\_state\_unique - Deletes expired pending or claiming duplicate mcp_oauth_flows rows, then replaces idx_mcp_oauth_flows_state with a UNIQUE index built concurrently. It keeps a non-unique index and warns if duplicates remain. Non-reversible: deleted rows cannot be restored.
