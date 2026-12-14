---
title: "Client Configuration: Header Filtering"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/client.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Client Configuration: Header Filtering."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-client.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-client-3.md
---

# Client Configuration

> Source: https://docs.getbifrost.ai/deployment-guides/helm/client.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Client Configuration: Header Filtering.

## Header Filtering

Controls which x-bf-eh-* headers are forwarded to upstream LLM providers.

| Parameter | Description | Default |
| - | - | - |
| bifrost.client.headerFilterConfig.allowlist | Only these headers are forwarded (whitelist mode) | [] |
| bifrost.client.headerFilterConfig.denylist | These headers are always blocked | [] |
| bifrost.client.requiredHeaders | Headers that must be present on every request | [] |
| bifrost.client.allowedHeaders | Additional headers permitted for CORS and WebSocket | [] |

When both lists are empty, all x-bf-eh-* headers pass through. Specifying an allowlist enables strict whitelist mode - only listed headers are forwarded.

The same lists apply to a caller's own headers on [relays](by-subject/bifrost/relays/bifrost-relays-configuration.md) (/relay/*). Baseline headers such as Content-Type, Accept and User-Agent are always forwarded there.

```yaml theme={null}
bifrost:
  client:
    headerFilterConfig:
      allowlist:
        - "x-bf-eh-anthropic-version"
        - "x-bf-eh-openai-beta"
      denylist: []
    requiredHeaders:
      - "x-request-id"
```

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
