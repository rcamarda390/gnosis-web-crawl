---
title: "Storage: Azure Blob Storage"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/storage.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Storage: Azure Blob Storage."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage-7.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage-9.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/helm/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Storage: Azure Blob Storage.

## Azure Blob Storage

Create the container first; bucket is its name. endpoint uses DefaultAzureCredential with managed identity, workload identity, or environment service-principal credentials, separate from Azure model-provider credentials.

```yaml theme={null}
storage:
  logsStore:
    objectStorage:
      enabled: true
      type: azure
      bucket: "bifrost-logs"  # existing container
      endpoint: "https://myaccount.blob.core.windows.net"
      prefix: "bifrost"
      compress: true
```

For connection-string authentication, omit endpoint and reference a Kubernetes Secret whose connection-string key contains the connection string:

```yaml theme={null}
storage:
  logsStore:
    objectStorage:
      enabled: true
      type: azure
      bucket: "bifrost-logs"
      existingSecret: "azure-storage-credentials"
      prefix: "bifrost"
      compress: true
```

Use only one of endpoint, connectionString, or existingSecret. Grant Storage Blob Data Contributor on the container, or equivalent read/write/list/delete access. Blob index-tag permissions are not needed.

For Parquet logs, set format: parquet; compression accepts snappy (default), none, gzip, or zstd. JSON accepts none or gzip. Explicit compression overrides compress.

Restart after configuration or credential changes; identity tokens refresh automatically. For lifecycle rules and migration precautions, see [Azure operations](by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md).

## MinIO (Self-Hosted)

```yaml theme={null}
storage:
  logsStore:
    objectStorage:
      enabled: true
      type: s3
      bucket: "bifrost-logs"
      prefix: "bifrost"
      compress: false

      region: us-east-1          # can be any value for MinIO
      endpoint: "http://minio.minio-ns.svc.cluster.local:9000"
      accessKeyId: "env.MINIO_ACCESS_KEY"
      secretAccessKey: "env.MINIO_SECRET_KEY"
      forcePathStyle: true        # required for MinIO
```

Apply any of the object storage options above with:

```bash theme={null}
helm upgrade bifrost bifrost/bifrost \
  --reuse-values \
  -f object-storage-values.yaml
```

## Vector Store

A vector store is required for [semantic caching](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-plugins.md). Choose from Weaviate, Redis, or Qdrant (embedded or external), Pinecone (external only), pgvector (the chart's PostgreSQL or an external one), or Chromem (in-process).

## Weaviate

```yaml theme={null}
vectorStore:
  enabled: true
  type: weaviate
  weaviate:
    enabled: true          # deploy embedded Weaviate
    replicas: 1
    persistence:
      enabled: true
      size: 20Gi
    resources:
      requests:
        cpu: 500m
        memory: 1Gi
      limits:
        cpu: 2000m
        memory: 4Gi
```

External Weaviate:

```yaml theme={null}
vectorStore:
  enabled: true
  type: weaviate
  weaviate:
    enabled: false
    external:
      enabled: true
      scheme: https
      host: "weaviate.example.com"
      apiKey: "env.WEAVIATE_API_KEY"
      grpcHost: "weaviate-grpc.example.com"
      grpcSecured: true
      existingSecret: "weaviate-credentials"
      apiKeyKey: "api-key"
```
