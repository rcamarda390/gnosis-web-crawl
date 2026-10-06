---
title: "Secret Management: Common fields"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/secret-management.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Secret Management: Common fields."
relates_to: ["bifrost-deployment-guides-helm-secret-management", "bifrost-deployment-guides-helm-secret-management-2"]
---

# Secret Management

> Source: https://docs.getbifrost.ai/deployment-guides/helm/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Secret Management: Common fields.

## Common fields

These apply regardless of backend:

| Field | Required | Description |
| - | - | - |
| `enabled` | Yes | Enable vault integration. |
| `type` | Yes | Backend: `aws-secrets-manager`, `gcp-secret-manager`, or `hashicorp-vault`. |
| `prefix` | No | Path prefix for Bifrost-managed secrets. Defaults to `bifrost`. |
| `accessMode` | No | `read_only` (default) - resolve refs only. `read_and_write` - also auto-store plaintext values and delete owned secrets on removal. |

***

## Using vault references

Once configured, any secret field accepts a `vault.<path>` reference:

```yaml theme={null}
bifrost:
  providers:
    openai:
      keys:
        - value: vault.bifrost/providers/openai/key
          models:
            - gpt-4o
            - gpt-4o-mini
```

***

## Full example

```yaml theme={null}
# vault-values.yaml
storage:
  configStore:
    type: postgres
    vaultStore:
      enabled: true
      type: aws-secrets-manager
      prefix: bifrost
      accessMode: read_and_write
      aws:
        region: us-east-1

bifrost:
  providers:
    openai:
      keys:
        - value: vault.bifrost/providers/openai/key
          models:
            - gpt-4o
            - gpt-4o-mini
    anthropic:
      keys:
        - value: vault.bifrost/providers/anthropic/key
          models:
            - claude-opus-4-8
            - claude-sonnet-4-6
```

```bash theme={null}
helm install bifrost bifrost/bifrost -f vault-values.yaml
```

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
