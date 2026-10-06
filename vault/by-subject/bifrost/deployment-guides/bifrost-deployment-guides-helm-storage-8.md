---
title: "Storage: Pinecone"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/storage.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Storage: Pinecone."
relates_to: ["bifrost-deployment-guides-helm-storage", "bifrost-deployment-guides-helm-storage-7"]
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/helm/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Storage: Pinecone.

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

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
