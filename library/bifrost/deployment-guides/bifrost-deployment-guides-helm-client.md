---
title: "Client Configuration"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/client.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Client Configuration."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-client-2.md
---

# Client Configuration

> Source: https://docs.getbifrost.ai/deployment-guides/helm/client.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Client Configuration.

> Configure the Bifrost client: connection pool, logging, CORS, header filtering, compat shims, and MCP settings

The bifrost.client block controls how Bifrost manages its internal worker pool, request logging, authentication enforcement, header policies, SDK compatibility shims, and MCP agent behaviour. All settings map directly to the client section of the rendered config.json.

## Connection Pool

| Parameter | Description | Default |
| - | - | - |
| bifrost.client.initialPoolSize | Pre-allocated worker goroutines per provider queue | 300 |
| bifrost.client.dropExcessRequests | Drop requests when queue is full instead of waiting | false |

A larger pool reduces latency spikes under burst load at the cost of higher baseline memory. For production workloads with multiple providers, 1000 is a common starting point.

```yaml theme={null}
# client-pool.yaml
image:
  tag: "v1.4.11"

bifrost:
  client:
    initialPoolSize: 1000
    dropExcessRequests: true   # Return 429 instead of queuing indefinitely
```

```bash theme={null}
helm install bifrost bifrost/bifrost -f client-pool.yaml

# Or set inline
helm upgrade bifrost bifrost/bifrost \
  --reuse-values \
  --set bifrost.client.initialPoolSize=1000 \
  --set bifrost.client.dropExcessRequests=true
```

## Request & Response Logging

| Parameter | Description | Default |
| - | - | - |
| bifrost.client.enableLogging | Log all LLM requests and responses | true |
| bifrost.client.disableContentLogging | Strip message content from logs (keeps metadata) | false |
| bifrost.client.logRetentionDays | Days to retain log entries in the store | 365 |
| bifrost.client.loggingHeaders | HTTP request headers to capture in log metadata | [] |

Set disableContentLogging: true for HIPAA / PCI compliance workloads where message content must not be persisted.

```yaml theme={null}
bifrost:
  client:
    enableLogging: true
    disableContentLogging: true    # PII / compliance: store metadata only
    logRetentionDays: 90
    loggingHeaders:
      - "x-request-id"
      - "x-user-id"
```

```bash theme={null}
helm upgrade bifrost bifrost/bifrost \
  --reuse-values \
  --set bifrost.client.disableContentLogging=true \
  --set bifrost.client.logRetentionDays=90
```

## Security & CORS

| Parameter | Description | Default |
| - | - | - |
| bifrost.client.allowedOrigins | CORS allowed origins | ["*"] |
| bifrost.client.enforceGovernanceHeader | Require x-bf-vk virtual-key header on every request | false |
| bifrost.client.maxRequestBodySizeMb | Maximum allowed request body size | 100 |
| bifrost.client.whitelistedRoutes | Routes that bypass auth middleware | [] |

```yaml theme={null}
bifrost:
  client:
    allowedOrigins:
      - "https://app.yourdomain.com"
      - "https://admin.yourdomain.com"
    enforceGovernanceHeader: true  # Every request must carry a virtual key
    maxRequestBodySizeMb: 50
    whitelistedRoutes:
      - "/health"
      - "/metrics"
```

```bash theme={null}
helm install bifrost bifrost/bifrost \
  --set image.tag=v1.4.11 \
  --set bifrost.client.enforceGovernanceHeader=true
```
