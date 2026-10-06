---
title: "Overview"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/moving-from-oss/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview."
relates_to: ["bifrost-enterprise-moving-from-oss-overview-2"]
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/moving-from-oss/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview.

> What carries over from open-source Bifrost, what changes, and how to migrate your SQLite config store to PostgreSQL before upgrading.

Bifrost Enterprise is a strict superset of open-source Bifrost - every provider, plugin, integration, and `config.json` field you use in OSS continues to work in Enterprise without changes. The handful of things that *do* change are operational: how you run the gateway at scale, how you store its state, and how you harden it for production. This section walks through each of those.

<CardGroup cols={2}>
  <Card title="Sizing & redundancy" icon="server" href="/enterprise/moving-from-oss/sizing">
    How many Bifrost pods you need, what PostgreSQL hardware to budget for, and where object storage fits in.
  </Card>

  <Card title="Cross-region topology" icon="globe" href="/enterprise/moving-from-oss/cross-region">
    Why Bifrost tolerates geographically distributed deployments without putting DB latency on the request path.
  </Card>

  <Card title="Security hardening" icon="shield" href="/enterprise/moving-from-oss/security-hardening">
    The non-negotiable controls to enable before exposing Enterprise to real traffic.
  </Card>

  <Card title="Versioning" icon="code-branch" href="/enterprise/moving-from-oss/versioning">
    Enterprise and OSS run on independent version numbers - check the changelog for the OSS base, never derive from the Enterprise version.
  </Card>

  <Card title="Version migrations" icon="arrow-up-right-dots" href="/enterprise/migration-guides/v1.4.0">
    Breaking changes between Enterprise releases. Apply these *after* moving from OSS.
  </Card>
</CardGroup>

## What carries over

Anything that lives in `config.json` works identically in Enterprise - same schema, same provider blocks, same governance entities, same plugin configuration. SDK integrations (OpenAI, Anthropic, Bedrock, GenAI, LiteLLM, LangChain, PydanticAI), drop-in headers, MCP servers, and custom plugins all transfer without modification. See the [Enterprise overview](/enterprise/overview) for the full feature delta.

## What does not carry over: SQLite

<Warning>
  **Enterprise does not support SQLite as a config or log store.** SQLite is single-writer and single-host by design, which is incompatible with HA clustering, cross-region replicas, and the connection-pool patterns Enterprise relies on. You must migrate to PostgreSQL before starting the Enterprise upgrade.
</Warning>

Open-source Bifrost ships with a SQLite store as the zero-config default. Enterprise requires PostgreSQL for both the config store and the log store. Any production-grade PostgreSQL distribution works: Amazon RDS, Aurora PostgreSQL, Google Cloud SQL, AlloyDB, Azure Database for PostgreSQL, Crunchy Bridge, or self-managed PG 16+.
