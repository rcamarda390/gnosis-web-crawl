---
title: "Storage: Qdrant"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/storage.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Storage: Qdrant."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage-9.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/helm/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage: Qdrant.

## Qdrant

```yaml theme={null}
vectorStore:
  enabled: true
  type: qdrant
  qdrant:
    enabled: true          # deploy embedded Qdrant
    persistence:
      size: 10Gi
```

External Qdrant:

```bash theme={null}
kubectl create secret generic qdrant-credentials \
  --from-literal=api-key='your-qdrant-api-key'
```

```yaml theme={null}
vectorStore:
  enabled: true
  type: qdrant
  qdrant:
    enabled: false
    external:
      enabled: true
      host: "qdrant.example.com"
      port: 6334
      useTls: true
      existingSecret: "qdrant-credentials"
      apiKeyKey: "api-key"
```

## Pinecone

Pinecone is external-only.

```bash theme={null}
kubectl create secret generic pinecone-credentials \
  --from-literal=api-key='your-pinecone-api-key'
```

```yaml theme={null}
vectorStore:
  enabled: true
  type: pinecone
  pinecone:
    external:
      enabled: true
      indexHost: "your-index.svc.us-east1-gcp.pinecone.io"
      existingSecret: "pinecone-credentials"
      apiKeyKey: "api-key"
```

Apply any of the vector store options above with:

```bash theme={null}
helm install bifrost bifrost/bifrost \
  --set image.tag=v1.4.11 \
  -f storage-values.yaml
```
