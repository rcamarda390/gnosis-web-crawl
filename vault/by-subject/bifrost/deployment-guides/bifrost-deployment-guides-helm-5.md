---
title: "Quick Start: Operations"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Quick Start: Operations."
relates_to: ["bifrost-deployment-guides-helm", "bifrost-deployment-guides-helm-4"]
---

# Quick Start

> Source: https://docs.getbifrost.ai/deployment-guides/helm.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Quick Start: Operations.

## Operations

### Upgrade

```bash theme={null}
helm repo update

# Upgrade reusing all existing values
helm upgrade bifrost bifrost/bifrost --reuse-values

# Upgrade with new values
helm upgrade bifrost bifrost/bifrost -f your-values.yaml

# Upgrade and override a single field
helm upgrade bifrost bifrost/bifrost \
  --reuse-values \
  --set image.tag=v1.4.11
```

### Rollback

```bash theme={null}
helm history bifrost
helm rollback bifrost          # to previous revision
helm rollback bifrost 2        # to specific revision
```

### Scale

```bash theme={null}
kubectl scale deployment bifrost --replicas=5

# Or via Helm
helm upgrade bifrost bifrost/bifrost \
  --reuse-values \
  --set replicaCount=5
```

### Uninstall

```bash theme={null}
helm uninstall bifrost

# Also remove PVCs (permanently deletes all data)
kubectl delete pvc -l app.kubernetes.io/instance=bifrost
```

***

## Monitoring

### Prometheus Metrics

Bifrost exposes Prometheus metrics at `/metrics`.

Enable ServiceMonitor for automatic scraping:

```yaml theme={null}
serviceMonitor:
  enabled: true
  interval: 30s
  scrapeTimeout: 10s
```

### Health Checks

Check pod health:

```bash theme={null}
# View pod status
kubectl get pods -l app.kubernetes.io/name=bifrost

# Check logs
kubectl logs -l app.kubernetes.io/name=bifrost --tail=100

# Describe pod
kubectl describe pod -l app.kubernetes.io/name=bifrost
```

### Metrics Endpoints

```bash theme={null}
# Port forward
kubectl port-forward svc/bifrost 8080:8080

# Check metrics
curl http://localhost:8080/metrics

# Check health
curl http://localhost:8080/health
```

***

## Configuration Guides

<CardGroup cols={3}>
  <Card title="Values Reference" icon="sliders" href="/deployment-guides/helm/values">
    All parameters, secret references, advanced config, example patterns
  </Card>

  <Card title="Client Configuration" icon="gear" href="/deployment-guides/helm/client">
    Pool size, logging, CORS, header filtering, compat shims, MCP settings
  </Card>

  <Card title="Provider Setup" icon="plug" href="/deployment-guides/helm/providers">
    OpenAI, Anthropic, Azure, Bedrock, Vertex, Groq, self-hosted
  </Card>

  <Card title="Storage" icon="database" href="/deployment-guides/helm/storage">
    SQLite, PostgreSQL, ClickHouse logs, object storage for logs, vector stores
  </Card>

  <Card title="Plugins" icon="puzzle-piece" href="/deployment-guides/helm/plugins">
    Telemetry, logging, semantic cache, OTel, Datadog, governance
  </Card>

  <Card title="Governance" icon="shield" href="/deployment-guides/helm/governance">
    Budgets, rate limits, virtual keys, routing rules
  </Card>

  <Card title="Alerting" icon="bell" href="/deployment-guides/helm/alerting">
    Alert channels, CEL rules, history retention, webhook network controls
  </Card>

  <Card title="Cluster Mode" icon="network-wired" href="/deployment-guides/helm/cluster">
    Multi-replica HA, gossip, peer discovery
  </Card>

  <Card title="Troubleshooting" icon="wrench" href="/deployment-guides/helm/troubleshooting">
    Pod startup, database, ingress, PVC, secrets, performance
  </Card>

  <Card title="Secret Management" icon="vault" href="/deployment-guides/helm/secret-management">
    AWS Secrets Manager, GCP Secret Manager, HashiCorp Vault - vault references in provider keys and credentials
  </Card>
</CardGroup>

***

## Resources

* [Helm Chart Repository](https://github.com/maximhq/bifrost/tree/main/helm-charts)
* [Artifact Hub](https://artifacthub.io/packages/helm/bifrost/bifrost)
* [Example Configurations](https://github.com/maximhq/bifrost/tree/main/helm-charts/bifrost/values-examples)
* [GitHub Issues](https://github.com/maximhq/bifrost/issues)

## Next Steps

1. Configure [provider keys](/providers/supported-providers/overview)
2. Enable [plugins](/plugins/getting-started)
3. Set up [observability](/features/observability/default)
4. Configure [governance](/features/governance/virtual-keys)

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
