---
title: "Log Exports: Permissions"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/log-exports.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Log Exports: Permissions."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports-7.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports-9.md
---

# Log Exports

> Source: https://docs.getbifrost.ai/enterprise/log-exports.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Log Exports: Permissions.

## Permissions

A node needs the usual permissions on its own bucket (see Required IAM permissions). On a peer S3 bucket it reads and deletes, and never writes:

```json theme={null}
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "PeerBucket",
      "Effect": "Allow",
      "Action": ["s3:ListBucket"],
      "Resource": "arn:aws:s3:::bifrost-logs-singapore"
    },
    {
      "Sid": "PeerObjects",
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:DeleteObject"],
      "Resource": "arn:aws:s3:::bifrost-logs-singapore/*"
    }
  ]
}
```

s3:ListBucket makes a read of a missing key answer not-found instead of access denied, which is what the startup check relies on. Add kms:Decrypt on the peer bucket's key if it uses KMS. Use role_arn on the peer entry to assume a role that the bucket owner grants, so no static keys move between regions. On GCS, grant storage.objects.get and storage.objects.delete, for example a custom role with those two permissions; roles/storage.objectViewer alone cannot delete. On Azure, Storage Blob Data Reader cannot delete either, so grant Storage Blob Data Contributor on the peer container, or a custom role with read and delete on blobs. The startup check only reads, so no create permission is needed anywhere.

## Things to know

* Retention runs per bucket. The retention cleaner deletes database rows only. Give every regional bucket its own lifecycle rule with the same retention, which also expires the copies that moves leave behind, as described in What does NOT get deleted automatically.
* Set id before regions share a database. Rows written without an id have no object_store_id, and every node reads them from its own bucket. Logs another region wrote that way stay unreadable outside that region.
* Keep ids stable. Rows keep the id they were written with, so do not rename an id once rows carry it.
* An unreachable peer does not stop startup. Bifrost logs a warning and starts. That region's logs open without their payload until the peer answers.
* Unknown ids are skipped. A row naming an id the node has no config for opens without its payload, and Bifrost logs a warning naming the missing id. Deleting the log leaves its object in place. A late update still writes the row's columns, but its payload is not uploaded. MCP tool log and A2A log updates that change a body return an error and change nothing.
* Opening another region's log is a cross-region read. Expect that region's latency and your cloud's inter-region transfer cost per log opened. The list view reads only the database and is unaffected.
* Helm. The chart has no values for id or object_storage_peers yet. Use BYO config.json.

## Configuration via Helm

Use the chart's storage.logsStore.objectStorage values. For Azure identity mode:

```yaml theme={null}
storage:
  logsStore:
    objectStorage:
      enabled: true
      type: azure
      bucket: bifrost-logs
      endpoint: https://myaccount.blob.core.windows.net
      prefix: bifrost
      compress: true
```

For connection-string authentication, replace endpoint with existingSecret naming a Kubernetes Secret. Its default key is connection-string; override it with connectionStringKey. See [Helm storage](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage.md) for an example.

### BYO config.json

If you prefer to manage the full config.json yourself, mount it as a Secret and point the chart at it. Use the same logs_store.object_storage blocks shown in the config.json section verbatim.

## Configuration via the UI

The web UI does not currently expose a form for logs_store.object_storage. To enable payload offload:

1. Edit config.json (or the Helm values) using the snippets above.
2. Restart Bifrost so the new log store wiring takes effect.
3. Confirm new requests are landing in the bucket by browsing the configured prefix/ path.

Once configured, the existing Logs screen in the UI transparently fetches payloads from object storage when you open a log entry. No UI changes are needed on the read path.
