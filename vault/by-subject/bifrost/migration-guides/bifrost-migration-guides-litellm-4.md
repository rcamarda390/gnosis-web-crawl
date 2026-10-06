---
title: "Migrating from LiteLLM: Idempotency and re-running"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/litellm.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating from LiteLLM: Idempotency and re-running."
relates_to: ["bifrost-migration-guides-litellm", "bifrost-migration-guides-litellm-3"]
---

# Migrating from LiteLLM

> Source: https://docs.getbifrost.ai/migration-guides/litellm.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating from LiteLLM: Idempotency and re-running.

## Idempotency and re-running

The migration is safe to run multiple times:

* Entities that already exist return HTTP 409 and are treated as success.
* Custom-provider names are a deterministic hash of `(base provider, api_base)`, so the same deployment always maps to the same provider.
* Virtual keys whose allow-list covers "all proxy models" are expanded to **all** providers currently in Bifrost - not just those found during the run - so providers added between runs are also covered.

<Warning>
  Re-running creates **new** virtual keys for any VK that was previously created unlinked or skipped, but it does not reconcile or update entities that already exist. Review the report after each run.
</Warning>

***

## Troubleshooting

**Secrets not decrypting / empty key values**

Database-stored credentials need `LITELLM_DB_URL` and the correct `LITELLM_SALT_KEY`. If the salt key differs from the master key, set it explicitly. Keys that resolve to empty are reported and skipped (model configs are still created).

**Providers showing up as skipped**

Check the `REPORT skipped providers` section. Common causes: a partial wildcard model, an unsupported provider, or a custom `api_base` on a base provider Bifrost cannot wrap.

**Teams or virtual keys created but are not linked**

Owner resolution depends on migration order and on aliases. Ensure organizations have an `organization_alias` and teams have a `team_alias`, and that the dependency chain (orgs → teams → users → VKs) completed without failures.

**Users skipped**

Bifrost requires an email. LiteLLM users with no `user_email` are skipped and listed in the report.

**Virtual keys work in Bifrost but old tokens fail**

VK token values are not migrated - Bifrost generates new ones. Re-issue the new `sk-bf-*` values to your callers.

**Provider create rejected during VK migration**

A virtual key can only reference providers that exist in Bifrost. If a provider's migration failed, its allow-list entries are dropped and reported. Fix the provider migration and re-run.

***

## Next steps

* **[Virtual Keys](/features/governance/virtual-keys)** - Manage the migrated virtual keys, their provider configs, and ownership.
* **[Budget and Limits](/features/governance/budget-and-limits)** - Review and adjust the migrated budgets and rate limits.
* **[Provider Configuration](/quickstart/gateway/provider-configuration)** - Configure the migrated providers and keys.
* **[LiteLLM SDK integration](/integrations/litellm-sdk)** - Keep using the LiteLLM SDK against Bifrost.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
