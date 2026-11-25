---
title: "Secret Management: Full example"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/secret-management.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secret Management: Full example."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-secret-management.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-secret-management-3.md
---

# Secret Management

> Source: https://docs.getbifrost.ai/deployment-guides/helm/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secret Management: Full example.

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
