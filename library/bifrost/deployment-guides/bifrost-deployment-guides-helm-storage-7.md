---
title: "Storage: AWS S3"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/storage.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Storage: AWS S3."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage-6.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage-8.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/helm/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage: AWS S3.

## AWS S3

Required IAM permissions

The IAM user or role needs the following permissions on your bucket:

```json theme={null}
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "BucketAccess",
      "Effect": "Allow",
      "Action": ["s3:ListBucket"],
      "Resource": "arn:aws:s3:::bifrost-logs"
    },
    {
      "Sid": "ObjectAccess",
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject",
        "s3:DeleteObject",
        "s3:PutObjectTagging",
        "s3:GetObjectTagging"
      ],
      "Resource": "arn:aws:s3:::bifrost-logs/*"
    }
  ]
}
```

```bash theme={null}
kubectl create secret generic s3-credentials \
  --from-literal=access-key-id='AKIAIOSFODNN7EXAMPLE' \
  --from-literal=secret-access-key='wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY'
```

```yaml theme={null}
storage:
  logsStore:
    objectStorageExcludeFields:
      - output_message
    objectStorageExcludeRequestTypes:
      - list_models
    objectStorage:
      enabled: true
      type: s3
      bucket: "bifrost-logs"
      prefix: "bifrost"
      compress: true           # gzip compression

      # S3 configuration
      region: us-east-1
      accessKeyId: "env.S3_ACCESS_KEY_ID"
      secretAccessKey: "env.S3_SECRET_ACCESS_KEY"
      # endpoint: ""           # Custom endpoint for MinIO / Cloudflare R2
      # forcePathStyle: false  # Set true for MinIO

bifrost:
  # inject S3 credentials as env vars
  providerSecrets:
    s3-access-key:
      existingSecret: "s3-credentials"
      key: "access-key-id"
      envVar: "S3_ACCESS_KEY_ID"
    s3-secret-key:
      existingSecret: "s3-credentials"
      key: "secret-access-key"
      envVar: "S3_SECRET_ACCESS_KEY"
```

## AWS S3 (cont. 1)

storage.logsStore.objectStorageExcludeFields keeps selected LLM log payload fields in Postgres while still offloading the rest to object storage. Use DB payload field names such as output_message, input_history, raw_request, or raw_response. MCP logs always offload the full tool log and keep dashboard/table fields plus a 200-character input preview in Postgres.

storage.logsStore.objectStorageExcludeRequestTypes keeps whole request types out of object storage (for example list_models or embedding). Their logs are written to the logs database in full instead. Hidden logs (content logging disabled with retainContentInObjectStorage on) are still offloaded, so their content never lands in the database.

Using IAM role (IRSA / instance profile) instead of static keys:

```yaml theme={null}
storage:
  logsStore:
    objectStorage:
      enabled: true
      type: s3
      bucket: "bifrost-logs"
      region: us-east-1
      # No accessKeyId / secretAccessKey - uses SDK default chain
      roleArn: "arn:aws:iam::123456789012:role/BifrostS3Role"
```

## Google Cloud Storage

```bash theme={null}
kubectl create secret generic gcs-credentials \
  --from-literal=service-account-json="$(cat service-account-key.json)"
```

```yaml theme={null}
storage:
  logsStore:
    objectStorage:
      enabled: true
      type: gcs
      bucket: "bifrost-logs"
      prefix: "bifrost"
      compress: true

      # GCS configuration
      projectId: "my-gcp-project"
      credentialsJson: "env.GCS_CREDENTIALS_JSON"   # omit for Workload Identity

bifrost:
  providerSecrets:
    gcs-creds:
      existingSecret: "gcs-credentials"
      key: "service-account-json"
      envVar: "GCS_CREDENTIALS_JSON"
```
