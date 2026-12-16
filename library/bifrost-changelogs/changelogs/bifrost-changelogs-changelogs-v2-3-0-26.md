---
title: "v2.3.0: Config store: other non-reversible additions"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: Config store: other non-reversible additions."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-25.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-27.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: Config store: other non-reversible additions.

## Config store: other non-reversible additions

Each of these only adds a column or table and is safe during a rolling deploy. Its rollback refuses to run because dropping the column would destroy saved settings or credentials.

* add\_vertex\_aws\_workload\_identity\_column - Adds config_keys.vertex_aws_workload_identity_json.
* add\_oauth\_key\_config\_columns - Adds five oauth_* columns to config_keys (bounded by a 5s lock timeout).
* widen\_oauth2\_client\_controlled\_columns - Postgres only: changes OAuth2 state, scope and client_name columns from varchar to text. No rewrite, brief lock. No rollback.
* add\_warp\_api\_key\_id\_column - Adds warp_config.api_key_id, and clears and drops the earlier api_key column. warp_config is new in this release, so nothing is lost when upgrading from 2.2.6.
* add\_warp\_log\_embedding\_columns, add\_warp\_temperature\_reasoning\_columns - Add Warp embedding, search, temperature and reasoning settings.
* add\_virtual\_key\_disable\_content\_logging\_column - Adds nullable governance_virtual_keys.disable_content_logging.
* add\_agent\_gateway\_tables - Creates the agent registration, virtual key agent grant, push config and push delivery tables, and adds config_client.a2a_external_client_url.
* add\_agent\_push\_config\_tenant\_column - Adds tenant to the agent push config table.
* add\_ignore\_provider\_cost\_column - Adds config_providers.ignore_provider_cost (default false).
* add\_provider\_objects\_table - Creates provider_objects, which records the virtual key that created each file, batch, container or cached content.

## Config store: reversible additions

Each of these rolls back cleanly by dropping what it added.

* Columns:
  * add_virtual_key_delete_after_expire_column
  * add_client_config_delete_expired_virtual_keys_column
  * add_mcp_discovered_instructions_column
  * add_mcp_instruction_cap_columns
  * add_mcp_client_max_instructions_length_column
  * add_mcp_client_require_public_target_column
  * add_warp_history_retention_days_column
  * add_warp_additional_models_column
  * add_ttft_timeout_ms_column_to_routing_targets
  * add_mcp_code_mode_limits_client_column
  * add_compat_force_reasoning_only_models_to_responses_column
  * add_a2a_raw_capture_setting
  * add_100k_token_pricing_columns
  * add_decisions_pricing_columns
  * add_injected_tools_json_column
  * add_compat_convert_decision_to_responses_column
  * add_cloudflare_key_config_columns
  * add_mcp_oauth_private_allowlist_column
* Tables: add_warp_config_table
* Indexes, built concurrently on Postgres:
  * add_vk_provider_config_virtual_key_id_index
  * add_vk_mcp_configs_mcp_client_id_index
  * add_vk_provider_config_provider_and_key_indexes
  * add_virtual_keys_created_at_id_index
  * add_batch_jobs_file_id_indexes
  * add_provider_objects_object_id_index
* add\_virtual\_key\_business\_unit\_column - Adds governance_virtual_keys.business_unit_id with an index. The index is not built concurrently. The column starts empty, so the build is short, but it briefly blocks virtual key writes.
