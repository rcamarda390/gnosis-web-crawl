---
title: "Quick Start: Configuration Guides"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Quick Start: Configuration Guides."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-4.md
---

# Quick Start

> Source: https://docs.getbifrost.ai/deployment-guides/config-json.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quick Start: Configuration Guides.

## Configuration Guides

> [card] [Schema Reference](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md)
>
> Every top-level key, its type, default, and where it is documented

> [card] [Client Configuration](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md)
>
> Pool size, logging, CORS, header filtering, compat shims, MCP settings

> [card] [Provider Setup](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers.md)
>
> OpenAI, Anthropic, Azure, Bedrock, Vertex, Groq, self-hosted

> [card] [Storage](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md)
>
> config\_store, logs\_store, vector\_store - SQLite, PostgreSQL, ClickHouse, object storage

> [card] [Plugins](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-plugins.md)
>
> Semantic cache, OTel, Maxim, Datadog, custom plugins

> [card] [Cluster](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-cluster.md)
>
> Cluster mode with static peers or discovery backends (enterprise)

> [card] [Governance](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance.md)
>
> Virtual keys, budgets, rate limits, routing rules, admin auth

> [card] [Alerting](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-alerting.md)
>
> Alert channels, CEL rules, history retention, webhook network controls

> [card] [Guardrails](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails.md)
>
> Content moderation providers and CEL-based rules (enterprise)

> [card] [Secret Management](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-secret-management.md)
>
> AWS Secrets Manager, GCP Secret Manager, HashiCorp Vault, Azure Key Vault - vault references in provider keys and credentials (enterprise)

## Next Steps

1. Configure [provider keys](by-subject/bifrost/providers/bifrost-providers-supported-providers-overview.md)
2. Enable [plugins](by-subject/bifrost/plugins/bifrost-plugins-getting-started.md)
3. Set up [observability](by-subject/bifrost/features/bifrost-features-observability-default.md)
4. Configure [governance](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md)
5. Deploy [multiple nodes](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-multinode.md) with a shared config.json
