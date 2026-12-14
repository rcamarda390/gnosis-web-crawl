---
title: "Storage: Object Storage for Logs (cont. 4)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Storage: Object Storage for Logs (cont. 4)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-9.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-11.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Storage: Object Storage for Logs (cont. 4).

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

#### Object tags

Every log object Bifrost uploads carries tags. On S3 they are object tags, so lifecycle rules, replication filters, IAM conditions and S3 Metadata Tables can select objects by them without listing keys. GCS stores the same pairs as object metadata and Azure as blob metadata. Neither service filters lifecycle rules on custom metadata, so there the pairs describe an object you already hold rather than select objects for a rule.

Azure stores them as blob metadata, whose names must be identifiers, so the pairs change on the way in. Each character in a key other than an ASCII letter, digit or _ becomes _, a key starting with a digit gets a leading _, and values are URL-query-escaped. A tag team-name: platform ops is stored as team_name: platform+ops. Azure also ignores case in metadata names, so two keys that would end up with the same name, such as cost.center and Cost_Center, are rejected when you save them.

By default each log table writes these tags. A tag whose field is empty on a row, such as virtual_key_id on a request without a virtual key, is left off.

| Table | Default tags |
| - | - |
| logs | provider, model, status, object_type, virtual_key_id, selected_key_id, routing_rule_id, stream, has_error, date |
| mcp_logs | tool_name, server_label, status, virtual_key_id, has_error, date |
| agent_logs | agent_name, operation, record_kind, status, virtual_key_id, has_error, date |
| relay_logs | relay_name, kind, status, virtual_key_id, has_error, date |

## Object Storage for Logs (cont. 5)

To change them, set object_storage_tags in the client section, or edit Object storage tags under Logs Settings in the UI. A save from the UI or the API applies to the next upload without a restart, on every node of a cluster. Bifrost reads config.json at startup, so an edit to the file takes effect when the node restarts.

```json theme={null}
{
  "client": {
    "object_storage_tags": {
      "logs": [
        { "key": "provider", "field": "provider" },
        { "key": "model", "field": "model" },
        { "key": "status", "field": "status" },
        { "key": "virtual_key", "field": "virtual_key_name" },
        { "key": "date", "field": "date" },
        { "key": "team", "value": "platform" },
        { "key": "environment", "value": "env.DEPLOY_ENV" }
      ]
    }
  }
}
```

* A table you list replaces its default tags. A table you leave out keeps them, and an empty list writes no tags.
* Each tag sets field, read from the log row, or value. A value is a literal or env.VAR_NAME, read from the environment of the node that writes the object. Vault references are not supported.
* S3 allows at most 10 tags per object, so each table takes at most 10.
* Keys are up to 128 characters and values up to 256, using letters, digits, spaces and + - = . _ : / @. Lengths are counted as S3 counts them, in UTF-16, so a character outside the Basic Multilingual Plane counts as two. Keys cannot start with aws:. Characters outside that set in a field's value, such as & in a team name, are written as _.
* Saving through the API or UI rejects an env. value that is unset on the node handling the save. A node where it is unset writes the object without that tag and logs a warning.

Fields each table can use:
