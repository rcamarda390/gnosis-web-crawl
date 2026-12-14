---
title: "Log Exports: What gets deleted"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/log-exports.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Log Exports: What gets deleted."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports-5.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports-7.md
---

# Log Exports

> Source: https://docs.getbifrost.ai/enterprise/log-exports.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Log Exports: What gets deleted.

## What gets deleted

The cleaner deletes database rows older than now - retention_days (UTC). It deletes from the main Log table as well as the MCP tool logs table.

## What does NOT get deleted automatically

The retention cleaner deletes database rows, not stored payloads. Configure lifecycle rules for logs/, mcp-logs/, agent-logs/, and relay-logs/ under your configured prefix, with retention longer than log_retention_days to cover the cleaner's 24-hour interval, 15-30 minute jitter, and pass duration. For example, use 32 days for a 30-day log_retention_days setting. Allow more time for cleanup backlogs, failures, or downtime: missing payloads leave database rows readable without their offloaded content. Do not expire skills/ or the whole container.

Amazon S3 lifecycle rule (example)

```json theme={null}
{
  "Rules": [
    {
      "ID": "bifrost-logs-expire-32d",
      "Status": "Enabled",
      "Filter": { "Prefix": "bifrost/logs/" },
      "Expiration": { "Days": 32 }
    }
  ]
}
```

Apply with aws s3api put-bucket-lifecycle-configuration --bucket <bucket> --lifecycle-configuration file://lifecycle.json. See the AWS docs on [object lifecycle management](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html).

Google Cloud Storage lifecycle rule (example)

```json theme={null}
{
  "lifecycle": {
    "rule": [
      {
        "action": { "type": "Delete" },
        "condition": {
          "age": 32,
          "matchesPrefix": ["bifrost/logs/"]
        }
      }
    ]
  }
}
```

Apply with gcloud storage buckets update gs://<bucket> --lifecycle-file=lifecycle.json. See the GCS docs on [Object Lifecycle Management](https://cloud.google.com/storage/docs/lifecycle).

## Azure operations

Configure [Azure Blob lifecycle management](https://learn.microsoft.com/azure/storage/blobs/lifecycle-management-overview) for block blobs. Each prefixMatch includes the container name. For container bifrost-logs and prefix: bifrost, use:

* bifrost-logs/bifrost/logs/
* bifrost-logs/bifrost/mcp-logs/
* bifrost-logs/bifrost/agent-logs/
* bifrost-logs/bifrost/relay-logs/

Do not expire skills/ or the whole container. Early expiry makes historical payloads unreadable; soft delete and version retention can delay permanent removal.

Restart Bifrost after changing storage configuration or credentials. The SDK refreshes identity tokens automatically, but does not reload configuration.

Changing backends does not move existing data. Before switching:

1. Keep the destination's object_storage.prefix identical to the source. Historical payload lookups use the currently configured prefix, so changing it makes objects copied with their original keys unreadable. For example, retain bifrost/logs when migrating from the S3/GCS examples above rather than adopting the Azure example's bifrost.
2. Copy objects with their exact keys, Content-Type, Content-Encoding, and metadata.
3. Pause writes or synchronize remaining changes before restarting against the destination.
4. Check historical payload reads before removing the source.

## Manual deletes still cascade

Single and batch deletes triggered explicitly (via the UI's Delete log action or the underlying DeleteLog / DeleteLogs APIs) do remove the associated objects from S3, GCS, or Azure Blob Storage at the same time. Only the time-based retention sweep is bucket-blind.

A delete removes the object from the store the row names. When a row has moved between regions, the copy its previous region kept is not deleted: another region can move the row back and rewrite that key at any time, and a delete cannot rule that out first. Lifecycle rules on every peer bucket expire those copies, which is one more reason to set them on each region's bucket and not only on the local one.

## Multiple regions with one logs database

Run one Bifrost deployment per region against a shared logs database, and each region can upload payloads to a bucket in its own region. Give every bucket an id and list the other regions' buckets under object_storage_peers. Any region can then open, reprice and delete any log, wherever its payload was written.
