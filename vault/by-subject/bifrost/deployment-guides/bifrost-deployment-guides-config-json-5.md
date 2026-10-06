---
title: "Quick Start: Configuration Guides"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Quick Start: Configuration Guides."
relates_to: ["bifrost-deployment-guides-config-json", "bifrost-deployment-guides-config-json-4"]
---

# Quick Start

> Source: https://docs.getbifrost.ai/deployment-guides/config-json.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Quick Start: Configuration Guides.

## Configuration Guides

<CardGroup cols={2}>
  <Card title="Schema Reference" icon="brackets-curly" href="/deployment-guides/config-json/schema-reference">
    Every top-level key, its type, default, and where it is documented
  </Card>

  <Card title="Client Configuration" icon="gear" href="/deployment-guides/config-json/client">
    Pool size, logging, CORS, header filtering, compat shims, MCP settings
  </Card>

  <Card title="Provider Setup" icon="plug" href="/deployment-guides/config-json/providers">
    OpenAI, Anthropic, Azure, Bedrock, Vertex, Groq, self-hosted
  </Card>

  <Card title="Storage" icon="database" href="/deployment-guides/config-json/storage">
    config\_store, logs\_store, vector\_store - SQLite, PostgreSQL, ClickHouse, object storage
  </Card>

  <Card title="Plugins" icon="puzzle-piece" href="/deployment-guides/config-json/plugins">
    Semantic cache, OTel, Maxim, Datadog, custom plugins
  </Card>

  <Card title="Cluster" icon="circle-nodes" href="/deployment-guides/config-json/cluster">
    Cluster mode with static peers or discovery backends (enterprise)
  </Card>

  <Card title="Governance" icon="shield-check" href="/deployment-guides/config-json/governance">
    Virtual keys, budgets, rate limits, routing rules, admin auth
  </Card>

  <Card title="Alerting" icon="bell" href="/deployment-guides/config-json/alerting">
    Alert channels, CEL rules, history retention, webhook network controls
  </Card>

  <Card title="Guardrails" icon="shield-halved" href="/deployment-guides/config-json/guardrails">
    Content moderation providers and CEL-based rules (enterprise)
  </Card>

  <Card title="Secret Management" icon="vault" href="/deployment-guides/config-json/secret-management">
    AWS Secrets Manager, GCP Secret Manager, HashiCorp Vault - vault references in provider keys and credentials (enterprise)
  </Card>
</CardGroup>

***

## Next Steps

1. Configure [provider keys](/providers/supported-providers/overview)
2. Enable [plugins](/plugins/getting-started)
3. Set up [observability](/features/observability/default)
4. Configure [governance](/features/governance/virtual-keys)
5. Deploy [multiple nodes](/deployment-guides/how-to/multinode) with a shared `config.json`

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
