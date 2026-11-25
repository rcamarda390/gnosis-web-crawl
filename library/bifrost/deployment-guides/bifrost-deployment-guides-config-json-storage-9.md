---
title: "Storage: Object Storage for Logs (cont. 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Storage: Object Storage for Logs (cont. 2)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-8.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-10.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage: Object Storage for Logs (cont. 2).

## Object Storage for Logs (cont. 2)

> [accordion] Using KMS to encrypt your bucket?
>
> 1. Attach this IAM policy to whichever AWS principal Bifrost authenticates as: the IAM user behind access_key_id/secret_access_key, or the IAM role behind role_arn:
>
> ```json theme={null}
> {
>   "Version": "2012-10-17",
>   "Statement": [
>     {
>       "Sid": "KMSAccess",
>       "Effect": "Allow",
>       "Action": ["kms:GenerateDataKey", "kms:Decrypt"],
>       "Resource": "arn:aws:kms:us-east-1:123456789012:key/your-key-id"
>     }
>   ]
> }
> ```
>
> 2. If you're using a customer-managed key (not the AWS-managed aws/s3 key), it also needs permission granted separately on the key's own policy (in the KMS console). Add that same IAM user or role ARN there too ([AWS guide](https://repost.aws/knowledge-center/s3-bucket-access-default-encryption)). AWS-managed keys don't allow their key policy to be edited, so this step doesn't apply if you're using the default aws/s3 key.
>
> > [!NOTE]
> >
> > Default encryption applies KMS without requiring encryption headers from the uploader. Bifrost's IAM identity still needs the KMS permissions above regardless of encryption mode. If instead your bucket policy denies uploads that don't include the encryption header, note that Bifrost does not send that header, so uploads will fail under that policy.

#### Google Cloud Storage

```json theme={null}
{
  "logs_store": {
    "enabled": true,
    "type": "postgres",
    "config": { "...": "..." },
    "object_storage": {
      "type": "gcs",
      "bucket": "bifrost-logs",
      "prefix": "bifrost",
      "compress": true,
      "project_id": "env.GCP_PROJECT_ID",
      "credentials_json": "env.GCS_CREDENTIALS_JSON"
    }
  }
}
```

Omit credentials_json to use Application Default Credentials (Workload Identity, GCE metadata, gcloud auth).

| Field | Description |
| - | - |
| project_id | GCP project ID (supports env. prefix) |
| credentials_json | Service account JSON or path - omit for ADC |

#### Azure Blob Storage

## Object Storage for Logs (cont. 3)

Create the container before starting Bifrost. Set bucket to the container name, not the storage account name.

```json theme={null}
{
  "logs_store": {
    "enabled": true,
    "type": "sqlite",
    "config": { "path": "/app/data/logs.db" },
    "object_storage": {
      "type": "azure",
      "bucket": "bifrost-logs",
      "endpoint": "https://myaccount.blob.core.windows.net",
      "prefix": "bifrost",
      "compress": true
    }
  }
}
```

endpoint uses DefaultAzureCredential: managed identity, workload identity, or a service principal configured through AZURE_TENANT_ID, AZURE_CLIENT_ID, and AZURE_CLIENT_SECRET. These credentials are separate from Azure model-provider credentials.

For connection-string authentication, replace endpoint with "connection_string": "env.AZURE_STORAGE_CONNECTION_STRING". Set only one. bucket, endpoint, and connection_string accept environment or vault references and must resolve to nonempty values.

Grant Storage Blob Data Contributor on the container, or equivalent read/write/list/delete permissions. Blob index-tag permissions are not needed.

Azure supports JSON/gzip and Parquet for logs, and also stores skills files. See [Log exports](by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md) for format options.

> [!WARNING]
>
> Restart after changing storage configuration or credentials; identity tokens refresh automatically. Apply lifecycle expiry only to log paths, not skills/. Before switching stores, copy existing objects with their keys and content headers intact. See [Azure operations](by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md).

#### MinIO (Self-Hosted)

## Object Storage for Logs (cont. 4)

```json theme={null}
{
  "object_storage": {
    "type": "s3",
    "bucket": "bifrost-logs",
    "prefix": "bifrost",
    "compress": false,
    "region": "us-east-1",
    "endpoint": "http://minio.internal:9000",
    "access_key_id": "env.MINIO_ACCESS_KEY",
    "secret_access_key": "env.MINIO_SECRET_KEY",
    "force_path_style": true
  }
}
```
