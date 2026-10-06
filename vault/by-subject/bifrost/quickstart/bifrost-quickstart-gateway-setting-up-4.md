---
title: "Setting Up: PostgreSQL UTF8 Requirement"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/setting-up.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Setting Up: PostgreSQL UTF8 Requirement."
relates_to: ["bifrost-quickstart-gateway-setting-up", "bifrost-quickstart-gateway-setting-up-3"]
---

# Setting Up

> Source: https://docs.getbifrost.ai/quickstart/gateway/setting-up.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Setting Up: PostgreSQL UTF8 Requirement.

## PostgreSQL UTF8 Requirement

<Note>The minimum PostgreSQL version required is 16 or above.</Note>

<Note>
  For the log store, Bifrost creates materialized views to improve analytics performance. Ensure
  that the PostgreSQL user has the necessary permissions to perform these operations on the target
  schema.
</Note>

<Note>
  If you are behind PgBouncer in transaction pooling mode, RDS Proxy or any proxy that does not guarantee session affinity, Bifrost migrations may fail due to concurrent session locking issues.
</Note>

If you use PostgreSQL for `config_store` or `logs_store`, the target database must use `UTF8` encoding.

Use `template0` when creating the database so PostgreSQL applies UTF8 and locale settings explicitly:

```sql theme={null}
CREATE DATABASE bifrost
  WITH TEMPLATE template0
       ENCODING 'UTF8'
       LC_COLLATE '<your-locale>'
       LC_CTYPE '<your-locale>';
```

Use locale names that exist in your Postgres image/host (for example, `en_US.UTF-8`, `C.UTF-8`, or another installed UTF-8 locale).

Verify the database encoding:

```sql theme={null}
SELECT datname, pg_encoding_to_char(encoding) AS encoding
FROM pg_database
WHERE datname = 'bifrost';
```

If the database is not UTF8, Bifrost startup/migrations can fail with:

```text theme={null}
simple protocol queries must be run with client_encoding=UTF8
```

If you already created a SQL\_ASCII database, create a new UTF8 database and update your Bifrost DB config to point to it.

***

## Next Steps

Now that you have Bifrost running, explore these focused guides:

### Essential Topics

* **[Provider Configuration](./provider-configuration)** - Multiple providers, automatic failovers & load balancing
* **[Integrations](../../integrations/what-is-an-integration)** - Drop-in replacements for OpenAI, Anthropic, and GenAI SDKs
* **[Multimodal Support](./multimodal)** - Support for text, images, audio, and streaming, all behind a common interface.

### Advanced Topics

* **[Tracing](../../features/observability/default)** - Logging requests for monitoring and debugging
* **[MCP Tools](../../mcp/overview)** - Enable AI models to use external tools (filesystem, web search, databases)
* **[Governance](../../features/governance/virtual-keys)** - Usage tracking, rate limiting, and cost control
* **[Deployment](../../deployment-guides/k8s)** - Production setup and scaling

***

**Happy building with Bifrost!** 🚀

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
