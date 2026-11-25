---
title: "Log Exports: Azure Blob Storage"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/log-exports.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Log Exports: Azure Blob Storage."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports-4.md
---

# Log Exports

> Source: https://docs.getbifrost.ai/enterprise/log-exports.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Log Exports: Azure Blob Storage.

## Azure Blob Storage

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

| Field | Required | Notes |
| - | - | - |
| type | yes | Must be "azure". |
| bucket | yes | Pre-existing container name, not the storage account name. |
| endpoint | identity mode | Blob service URL for DefaultAzureCredential. |
| connection_string | connection-string mode | Connection string or secret reference, such as env.AZURE_STORAGE_CONNECTION_STRING. Omit endpoint. |
| prefix | optional | Object key prefix. Defaults to bifrost. |
| format, compression, compress | optional | Same JSON/gzip and Parquet options as S3. |

Set either endpoint or connection_string, not both. bucket and both authentication fields accept environment or vault references and must resolve to nonempty values.

Identity mode supports managed identity, workload identity, or a service principal configured through AZURE_TENANT_ID, AZURE_CLIENT_ID, and AZURE_CLIENT_SECRET. Azure model-provider credentials are not reused.

Grant Storage Blob Data Contributor on the container, or equivalent read/write/list/delete permissions. Attributes are stored as URL-encoded blob metadata, not index tags: no index-tag permissions are needed. URL-decode values when reading metadata outside Bifrost.

See examples/configs/withobjectstorageazure/config.json for a connection-string example.

## Payload format: JSON or Parquet

By default each offloaded payload is stored as a JSON object. Set format to parquet to store each payload as a single-row Parquet file instead, so the bucket can be queried directly with compatible data tools. Parquet is supported on S3 and Azure; GCS does not yet support it. The Athena examples below are S3-specific.

```json theme={null}
{
  "logs_store": {
    "object_storage": {
      "type": "s3",
      "bucket": "env.AWS_S3_BUCKET",
      "region": "env.AWS_REGION",
      "prefix": "bifrost/logs",
      "format": "parquet",
      "compression": "zstd"
    }
  }
}
```

Format and compression are separate settings:

| format | compression | Object key | Stored body |
| - | - | - | - |
| json | none (default) | <prefix>/logs/YYYY/MM/DD/HH/<id>.json.gz | Plain JSON with no Content-Encoding. The key keeps the .json.gz suffix even though the body is not compressed. |
| json | gzip | <prefix>/logs/YYYY/MM/DD/HH/<id>.json.gz | Gzipped JSON, stored with Content-Encoding: gzip. |
| parquet | none, gzip, snappy (default), zstd | <prefix>/logs/YYYY/MM/DD/HH/<id>.parquet | Parquet file using that page codec. No outer gzip or Content-Encoding is added, so the file stays readable by Parquet tooling. |

For json, the legacy compress: true is the same as compression: gzip.

MCP tool logs, A2A agent logs and Relay Logs follow the same layout under mcp-logs/, agent-logs/ and relay-logs/.

Each Parquet file holds one row. Every payload field becomes a nullable UTF8 column named after its database column (input_history, output_message, raw_request, token_usage, ...). String values are stored as is; nested values (for example MCP tool arguments) are stored as JSON text, and their column names are listed in the file's bifrost.json_columns key-value metadata. Objects are uploaded with Content-Type: application/vnd.apache.parquet.
