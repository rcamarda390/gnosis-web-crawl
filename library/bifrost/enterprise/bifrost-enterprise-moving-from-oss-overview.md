---
title: "Overview"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/moving-from-oss/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-moving-from-oss-overview-2.md
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/moving-from-oss/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview.

> What carries over from open-source Bifrost, what changes, and how to migrate your SQLite config store to PostgreSQL before upgrading.

Bifrost Enterprise is a strict superset of open-source Bifrost - every provider, plugin, integration, and config.json field you use in OSS continues to work in Enterprise without changes. The handful of things that *do* change are operational: how you run the gateway at scale, how you store its state, and how you harden it for production. This section walks through each of those.

> [card] [Sizing & redundancy](by-subject/bifrost/enterprise/bifrost-enterprise-moving-from-oss-sizing.md)
>
> How many Bifrost pods you need, what PostgreSQL hardware to budget for, and where object storage fits in.

> [card] [Cross-region topology](by-subject/bifrost/enterprise/bifrost-enterprise-moving-from-oss-cross-region.md)
>
> Why Bifrost tolerates geographically distributed deployments without putting DB latency on the request path.

> [card] [Security hardening](by-subject/bifrost/enterprise/bifrost-enterprise-moving-from-oss-security-hardening.md)
>
> The non-negotiable controls to enable before exposing Enterprise to real traffic.

> [card] [Versioning](by-subject/bifrost/enterprise/bifrost-enterprise-moving-from-oss-versioning.md)
>
> Enterprise and OSS run on independent version numbers - check the changelog for the OSS base, never derive from the Enterprise version.

> [card] [Version migrations](by-subject/bifrost/enterprise/bifrost-enterprise-migration-guides-v1-4-0.md)
>
> Breaking changes between Enterprise releases. Apply these *after* moving from OSS.

## What carries over

Anything that lives in config.json works identically in Enterprise - same schema, same provider blocks, same governance entities, same plugin configuration. SDK integrations (OpenAI, Anthropic, Bedrock, GenAI, LiteLLM, LangChain, PydanticAI), drop-in headers, MCP servers, and custom plugins all transfer without modification. See the [Enterprise overview](by-subject/bifrost/enterprise/bifrost-enterprise-overview.md) for the full feature delta.

## What does not carry over: SQLite

> [!WARNING]
>
> Enterprise does not support SQLite as a config or log store. SQLite is single-writer and single-host by design, which is incompatible with HA clustering, cross-region replicas, and the connection-pool patterns Enterprise relies on. You must migrate to PostgreSQL before starting the Enterprise upgrade.

Open-source Bifrost ships with a SQLite store as the zero-config default. Enterprise requires PostgreSQL for both the config store and the log store. Any production-grade PostgreSQL distribution works: Amazon RDS, Aurora PostgreSQL, Google Cloud SQL, AlloyDB, Azure Database for PostgreSQL, Crunchy Bridge, or self-managed PG 16+.
