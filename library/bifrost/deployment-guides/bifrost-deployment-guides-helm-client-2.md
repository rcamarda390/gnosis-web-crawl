---
title: "Client Configuration: Authentication"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/client.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Client Configuration: Authentication."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-client.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-client-3.md
---

# Client Configuration

> Source: https://docs.getbifrost.ai/deployment-guides/helm/client.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Client Configuration: Authentication.

## Authentication

| Parameter | Description | Default |
| - | - | - |
| bifrost.authConfig.isEnabled | Enable username/password auth for the API and dashboard | false |
| bifrost.authConfig.adminUsername | Admin username (plain text, prefer secret) | "" |
| bifrost.authConfig.adminPassword | Admin password (plain text, prefer secret) | "" |
| bifrost.authConfig.existingSecret | Kubernetes Secret name for credentials | "" |
| bifrost.authConfig.usernameKey | Key within the secret for username | "username" |
| bifrost.authConfig.passwordKey | Key within the secret for password | "password" |
| bifrost.authConfig.disableAuthOnInference | Skip auth check on /v1/* inference routes | false |

```bash theme={null}
# Create secret first
kubectl create secret generic bifrost-admin \
  --from-literal=username='admin' \
  --from-literal=password='your-secure-password'
```

```yaml theme={null}
bifrost:
  authConfig:
    isEnabled: true
    disableAuthOnInference: false
    existingSecret: "bifrost-admin"
    usernameKey: "username"
    passwordKey: "password"
```

```bash theme={null}
helm upgrade bifrost bifrost/bifrost \
  --reuse-values \
  -f auth-values.yaml
```

## Encryption

| Parameter | Description | Default |
| - | - | - |
| bifrost.encryptionKey | Optional encryption key (plain text - use encryptionKeySecret in production). If omitted, data is stored in plaintext. | "" |
| bifrost.encryptionKeySecret.name | Kubernetes Secret name containing the key | "" |
| bifrost.encryptionKeySecret.key | Key within the secret | "encryption-key" |

Always use a Kubernetes Secret in production:

```bash theme={null}
kubectl create secret generic bifrost-encryption \
  --from-literal=encryption-key='your-32-byte-encryption-key-here'
```

```yaml theme={null}
bifrost:
  encryptionKeySecret:
    name: "bifrost-encryption"
    key: "encryption-key"
```

```bash theme={null}
helm install bifrost bifrost/bifrost \
  --set image.tag=v1.4.11 \
  -f encryption-values.yaml
```

## Async Jobs & Database Pings

| Parameter | Description | Default |
| - | - | - |
| bifrost.client.disableDbPingsInHealth | Exclude DB connectivity from /health checks | false |
| bifrost.client.asyncJobResultTTL | TTL (seconds) for async job results | 3600 |

## Compat Shims

Compatibility flags that let Bifrost silently adapt request/response shapes for SDK integrations:

| Parameter | Description | Default |
| - | - | - |
| bifrost.client.compat.convertTextToChat | Wrap legacy text completions as chat messages | false |
| bifrost.client.compat.convertChatToResponses | Translate chat completions to Responses API format | false |
| bifrost.client.compat.shouldDropParams | Silently drop unsupported parameters instead of erroring | false |
| bifrost.client.compat.shouldConvertParams | Auto-convert parameter names across provider schemas | false |
| bifrost.client.compat.forceReasoningOnlyModelsToResponses | Route chat completions to the Responses API for models that cannot reason with tool calls, so reasoning is kept instead of forced off | true |

```yaml theme={null}
bifrost:
  client:
    compat:
      shouldDropParams: true     # Useful when proxying mixed SDK traffic
      convertTextToChat: true    # For clients using the legacy /v1/completions endpoint
```

## Prometheus Labels

Add custom labels to every Prometheus metric emitted by Bifrost:

```yaml theme={null}
bifrost:
  client:
    prometheusLabels:
      - name: "environment"
        value: "production"
      - name: "region"
        value: "us-east-1"
```
