---
title: "v2.2.0: 🐞 Fixed (cont. 10)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.0: 🐞 Fixed (cont. 10)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-8.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-10.md
---

# v2.2.0

> Source: https://docs.getbifrost.ai/changelogs/v2.2.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.0: 🐞 Fixed (cont. 10).

## 🐞 Fixed (cont. 10)

* Bedrock Mantle Base Path - Bedrock Mantle serves each model on exactly one of two base paths (v1 or openai/v1) and returns a 400 on the other. Hard-coded string matching in two packages covered only generations up to GPT-5 and Gemma 4, so GPT-6 and any future closed-generation model silently fell through to the wrong path. Resolution is centralized in ResolveBedrockMantleBasePath, backed by a bedrock_mantle_base_path datasheet field with family-name detection as the fallback, so a new generation needs a datasheet row rather than a code change
* Virtual Key allowed_models: ["*"] Handling Reverted - The wildcard handling for governance virtual keys is reverted. Configurations relying on allowed_models: ["*"] with an empty synced catalog return to the previous behaviour
* Helm perUserHeaderKeys Not Rendered - mcp.clientConfigs[].perUserHeaderKeys is mapped into the rendered config.json (thanks [@CallumWayve](https://github.com/CallumWayve)!)
* Helm Plural Access Profiles - Governance roles accept access_profiles as an array in the Helm and config schemas. Bifrost supports multiple access profiles but the schemas accepted only the deprecated singular access_profile. The singular form keeps rendering unchanged, the plural wins when both are present, and an explicitly empty plural list clears existing grants (thanks [@CarlosLanderas](https://github.com/CarlosLanderas)!)
* Sidebar Title Overflow - Long sidebar item titles are truncated instead of overflowing
* MCP Logs App Icon - App icons in the MCP logs table render at 20x20 and no longer shrink when the column is narrow

## 🗄️ Database Migrations

* add\_use\_openai\_endpoints\_column - Adds the use_openai_endpoints column to the provider keys table for Bedrock OpenAI-compatible endpoint routing. Reversible: the rollback drops the added column. Additive and nullable, so it is safe to run during a rolling upgrade.
* add\_time\_of\_day\_pricing\_columns - Adds off_peak_cost_multiplier and peak_hours to governance_model_pricing for time-of-day pricing. Reversible: the rollback drops both added columns. Additive and nullable, so it is safe to run during a rolling upgrade.
* mcp\_tool\_logs\_add\_governance\_snapshots - Adds twelve governance attribution columns to mcp_tool_logs: user_name, team_name, customer_name, business_unit_name, the team_ids/team_names, customer_ids/customer_names and business_unit_ids/business_unit_names pairs, plus budget_ids and rate_limit_ids. Reversible: the rollback drops all twelve in reverse order. Additive and nullable, so it is safe to run during a rolling upgrade. The twelve ALTER TABLEs run under a bounded DDL lock wait, so startup does not stall behind a long-running log transaction holding ACCESS EXCLUSIVE on a continuously written table.
