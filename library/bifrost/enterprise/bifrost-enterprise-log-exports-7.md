---
title: "Log Exports: How it works"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/log-exports.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Log Exports: How it works."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports-6.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports-8.md
---

# Log Exports

> Source: https://docs.getbifrost.ai/enterprise/log-exports.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Log Exports: How it works.

## How it works

* A node uploads only to its own object_storage. Once the upload lands, the node sets has_object on the log row together with object_store_id, the id of the bucket it wrote to.
* To open a log, a node reads the bucket the row names: its own, or the peer with that id. It builds the object key with that bucket's own prefix and format, so regions can use different prefixes, and JSON in one region and Parquet in another.
* Deletes from the UI or the API go to the bucket the row names.
* Some updates land on a different region from the one that wrote the log: a streamed completion, an MCP tool result, a Relay reply. The node reads the stored object from the other region, writes the merged object to its own bucket, and moves the row to its own id. If that row update fails, the row keeps pointing at the other region's copy. The other region's copy is never deleted by the move, because that region can move the row back and rewrite the same key at any time. It expires under that bucket's lifecycle rule.
* A2A log updates work differently, in every region and with or without peers: each update writes a new object revision. The node reads the stored object from the bucket the row names, updates the row to reference the new revision, deletes the previous object, and then uploads the new one. If that upload is dropped or fails, the row keeps only its database previews.
* A node never writes to a peer bucket. The reachability check at startup reads one key under the peer's prefix and takes a not-found answer as proof the bucket is reachable.

This applies to LLM, MCP tool, A2A and Relay logs.

## Configuration

Each region keeps its own bucket in object_storage and lists the others as peers. A peer entry takes the same fields as object_storage, plus a required id. The Mumbai deployment:

```json theme={null}
{
  "logs_store": {
    "enabled": true,
    "type": "postgres",
    "config": { "...": "..." },
    "object_storage": {
      "id": "ap-south-1",
      "type": "s3",
      "bucket": "bifrost-logs-mumbai",
      "region": "ap-south-1",
      "prefix": "bifrost",
      "compress": true
    },
    "object_storage_peers": [
      {
        "id": "ap-southeast-1",
        "type": "s3",
        "bucket": "bifrost-logs-singapore",
        "region": "ap-southeast-1",
        "prefix": "bifrost",
        "compress": true,
        "role_arn": "arn:aws:iam::123456789012:role/BifrostReadSingaporeLogs"
      }
    ]
  }
}
```

The Singapore deployment mirrors it: ap-southeast-1 in object_storage, ap-south-1 under object_storage_peers.

Each region needs its own config, because its id and its peer list differ. id, prefix, type, format and compression are plain strings and do not resolve env. references: a peer whose prefix is env.LOG_PREFIX looks for objects under the literal env.LOG_PREFIX/. The bucket, endpoint, region and credential fields resolve them as usual.

| Field | Description |
| - | - |
| object_storage.id | Names this bucket on the log rows whose payloads it holds. Up to 64 characters. Required when object_storage_peers is set |
| object_storage_peers | Other regions' buckets. Each entry takes the object_storage fields and a required id |

Bifrost refuses to start if object_storage_peers is set and object_storage.id is missing, if a peer has no id, if two buckets share an id, or if an id is longer than 64 characters.
