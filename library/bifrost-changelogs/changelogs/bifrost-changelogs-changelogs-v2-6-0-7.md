---
title: "v2.6.0: 🗄️ Database Migrations (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.6.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.6.0: 🗄️ Database Migrations (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-6.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-8.md
---

# v2.6.0

> Source: https://docs.getbifrost.ai/changelogs/v2.6.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.6.0: 🗄️ Database Migrations (cont. 1).

## 🗄️ Database Migrations (cont. 1)

* add\_usage\_estimation\_tokenizers\_json\_column - Adds the nullable tokenizer settings column to config_client for usage estimation. Reversible: rolls back by dropping the column.
* add\_datasheet\_overrides\_table - Creates governance_datasheet_overrides. Non-reversible: dropping it would delete user datasheet edits. The table is additive and older binaries ignore it.
* add\_databricks\_scopes\_column - Adds databricks_scopes to config_keys. Reversible: rolls back by dropping the column.
* add\_model\_routing\_suggestion\_schedules\_table - Creates the phrase suggestion schedules table. Reversible: rolls back by dropping the table.
* add\_model\_routers\_table - Creates model_routers. Non-reversible: dropping it would delete every model router.
* add\_model\_router\_targets\_and\_routing - Creates model_router_targets and adds routing columns to model_routers. Non-reversible: dropping it would delete every router's targets.
* add\_model\_router\_suggestions\_tier\_columns - Adds suggestion tier columns to model_routers. Reversible: rolls back by dropping the columns.
* add\_mcp\_client\_server\_type\_on\_slug\_column - Adds the nullable slug_code_mode setting to config_mcp_clients. Reversible: rolls back by dropping the column.
* add\_mcp\_client\_metadata\_url\_columns - Adds config_client.mcp_client_metadata_url and oauth_configs.client_metadata_document. Non-reversible: dropping them would discard the hosted document URL and which OAuth configs use Bifrost's document.
* add\_client\_config\_mcp\_openapi\_max\_spec\_mb\_column - Adds mcp_openapi_max_spec_mb to config_client. Reversible: rolls back by dropping the column.
* add\_client\_config\_bifrost\_url\_and\_bifrost\_mcp\_columns - Adds the Bifrost URL and Bifrost MCP settings to config_client. Reversible: rolls back by dropping the columns.
* add\_framework\_config\_openapi\_url\_column - Adds the OpenAPI URL to the framework config. Reversible: rolls back by dropping the column.

## 🗄️ Database Migrations (cont. 2)

* add\_warp\_management\_writes\_column - Adds management_writes to the Warp config. Reversible: without the column Warp offers reads only.
* add\_client\_config\_entity\_access\_profile\_mode\_column - Adds entity_access_profile_mode (default union) to config_client. Reversible: rolls back by dropping the column.
* add\_budget\_business\_unit\_id\_column - Adds a nullable business_unit_id owner column to governance_budgets. Reversible: rolls back by dropping the column.
* add\_budget\_business\_unit\_id\_index - Builds the business_unit_id index concurrently on PostgreSQL. Reversible: rolls back by dropping the index.
* add\_oauth2\_authorize\_requests\_device\_code\_columns - Adds the nullable device_code_hash and user_code_hash columns to oauth2_authorize_requests, with a bounded lock wait on PostgreSQL. Reversible: only short-lived sign-in state is dropped.
* add\_oauth2\_authorize\_requests\_device\_code\_indexes - Builds their unique indexes concurrently on PostgreSQL, so writes are never blocked. Reversible: rolls back by dropping the indexes.
* add\_client\_config\_mcp\_server\_max\_protocol\_version\_column - Adds mcp_server_max_protocol_version to config_client. Reversible: without the column /mcp serves every version, as before.
* agent\_logs\_add\_caller\_correlation\_id\_column - Adds caller_correlation_id to agent_logs. Non-reversible once any row records a value: the rollback refuses while one does.
* logs\_add\_model\_routing\_suggestion\_tables - Creates the log-store tables for phrase suggestions. Reversible: rolls back by dropping the tables.
* logs\_add\_model\_routing\_columns - Adds model router columns to logs. Non-reversible once any log records a router: the router a request was routed by cannot be recaptured, so the rollback refuses while one does.
