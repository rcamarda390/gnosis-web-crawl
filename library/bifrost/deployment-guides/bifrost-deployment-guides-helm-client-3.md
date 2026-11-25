---
title: "Client Configuration: MCP Agent Settings"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/client.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Client Configuration: MCP Agent Settings."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-client.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-client-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-client-4.md
---

# Client Configuration

> Source: https://docs.getbifrost.ai/deployment-guides/helm/client.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Client Configuration: MCP Agent Settings.

## MCP Agent Settings

| Parameter | Description | Default |
| - | - | - |
| bifrost.mcp.toolManagerConfig.maxAgentDepth | Maximum tool-call recursion depth for MCP agent mode | 10 |
| bifrost.mcp.toolManagerConfig.toolExecutionTimeout | Timeout per tool execution in seconds | 30 |
| bifrost.mcp.toolManagerConfig.codeModeBindingLevel | Code mode binding level (server or tool) | server |
| bifrost.mcp.toolManagerConfig.disableAutoToolInject | Disable automatic MCP tool injection | false |
| bifrost.mcp.toolSyncInterval | Global tool sync interval as a Go duration string in whole minutes (for example 10m). Use 0s to use the runtime default of 10 minutes; periodic sync cannot be turned off. Legacy bifrost.client.mcpToolSyncInterval: 0 means the same default. | 10m |
| bifrost.mcp.maxProtocolVersion | Newest MCP protocol version Bifrost offers MCP servers: auto (newest supported), 2026-07-28, 2025-11-25, or 2025-06-18. Unset keeps the stored value. Override per server with maxProtocolVersion on a bifrost.mcp.clientConfigs[] entry. See [Max Protocol Version](https://docs.getbifrost.ai/mcp/connecting-to-servers.md#max-protocol-version). | unset |

```yaml theme={null}
bifrost:
  mcp:
    toolSyncInterval: "15m"
    maxProtocolVersion: "auto"
    toolManagerConfig:
      maxAgentDepth: 15
      toolExecutionTimeout: 60
      codeModeBindingLevel: "tool"
      disableAutoToolInject: false
```

## Full Example

```yaml theme={null}
# client-full.yaml
image:
  tag: "v1.4.11"

bifrost:
  encryptionKeySecret:
    name: "bifrost-encryption"
    key: "encryption-key"

  authConfig:
    isEnabled: true
    disableAuthOnInference: false
    existingSecret: "bifrost-admin"
    usernameKey: "username"
    passwordKey: "password"

  client:
    initialPoolSize: 1000
    dropExcessRequests: true
    allowedOrigins:
      - "https://app.yourdomain.com"
    enableLogging: true
    disableContentLogging: false
    logRetentionDays: 90
    enforceGovernanceHeader: true
    maxRequestBodySizeMb: 100
    headerFilterConfig:
      allowlist: []
      denylist: []
    prometheusLabels:
      - name: "environment"
        value: "production"
  mcp:
    toolSyncInterval: "10m"
    toolManagerConfig:
      maxAgentDepth: 10
      toolExecutionTimeout: 30
      codeModeBindingLevel: "server"
      disableAutoToolInject: false
```

```bash theme={null}
# Create prerequisites
kubectl create secret generic bifrost-encryption \
  --from-literal=encryption-key='your-32-byte-encryption-key-here'

kubectl create secret generic bifrost-admin \
  --from-literal=username='admin' \
  --from-literal=password='your-secure-password'

# Install
helm install bifrost bifrost/bifrost -f client-full.yaml
```
