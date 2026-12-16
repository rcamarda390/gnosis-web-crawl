---
title: "Quick Start: Metrics Endpoints"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Quick Start: Metrics Endpoints."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-5.md
---

# Quick Start

> Source: https://docs.getbifrost.ai/deployment-guides/helm.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quick Start: Metrics Endpoints.

## Metrics Endpoints

```bash theme={null}
# Port forward
kubectl port-forward svc/bifrost 8080:8080

# Check metrics
curl http://localhost:8080/metrics

# Check health
curl http://localhost:8080/health
```

## Configuration Guides

> [card] [Values Reference](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values.md)
>
> All parameters, secret references, advanced config, example patterns

> [card] [Client Configuration](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-client.md)
>
> Pool size, logging, CORS, header filtering, compat shims, MCP settings

> [card] [Provider Setup](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers.md)
>
> OpenAI, Anthropic, Azure, Bedrock, Vertex, Groq, self-hosted

> [card] [Storage](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage.md)
>
> SQLite, PostgreSQL, ClickHouse logs, object storage for logs, vector stores

> [card] [Plugins](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-plugins.md)
>
> Telemetry, logging, semantic cache, OTel, Datadog, governance

> [card] [Governance](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-governance.md)
>
> Budgets, rate limits, virtual keys, routing rules

> [card] [Alerting](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-alerting.md)
>
> Alert channels, CEL rules, history retention, webhook network controls

> [card] [Cluster Mode](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-cluster.md)
>
> Multi-replica HA, gossip, peer discovery

> [card] [Troubleshooting](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-troubleshooting.md)
>
> Pod startup, database, ingress, PVC, secrets, performance

> [card] [Secret Management](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-secret-management.md)
>
> AWS Secrets Manager, GCP Secret Manager, HashiCorp Vault, Azure Key Vault - vault references in provider keys and credentials

## Resources

* [Helm Chart Repository](https://github.com/maximhq/bifrost/tree/main/helm-charts)
* [Artifact Hub](https://artifacthub.io/packages/helm/bifrost/bifrost)
* [Example Configurations](https://github.com/maximhq/bifrost/tree/main/helm-charts/bifrost/values-examples)
* [GitHub Issues](https://github.com/maximhq/bifrost/issues)

## Next Steps

1. Configure [provider keys](by-subject/bifrost/providers/bifrost-providers-supported-providers-overview.md)
2. Enable [plugins](by-subject/bifrost/plugins/bifrost-plugins-getting-started.md)
3. Set up [observability](by-subject/bifrost/features/bifrost-features-observability-default.md)
4. Configure [governance](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md)
