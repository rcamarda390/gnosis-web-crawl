---
title: "Amazon Security Lake: Configuration (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-log-connectors/security-lake.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Amazon Security Lake: Configuration (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-security-lake.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-security-lake-3.md
---

# Amazon Security Lake

> Source: https://docs.getbifrost.ai/enterprise/audit-log-connectors/security-lake.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Amazon Security Lake: Configuration (cont. 1).

## Configuration (cont. 1)

```json theme={null}
{
  "audit_logs": {
    "connectors": [
      {
        "type": "securitylake",
        "enabled": true,
        "config": {
          "location": "s3://aws-security-data-lake-us-east-1-abcd1234/ext/bifrost-audit/1.0/",
          "region": "us-east-1",
          "account_id": "123456789012",
          "role_arn": "arn:aws:iam::123456789012:role/AmazonSecurityLake-Provider-bifrost-audit-us-east-1",
          "external_id": "env.SECURITY_LAKE_EXTERNAL_ID",
          "flush_interval_seconds": 300
        }
      }
    ]
  }
}
```

Changing the location, region, account ID or role means you must enter the external ID and the access keys again before saving or sending a test event. To switch from access keys to the default credential chain, clear both key fields.

Send test event writes an object named bifrost-audit-test-<unix ms>-<id>.parquet holding one record tagged bifrost_connector_test. A successful test proves that the role can be assumed and that the location accepts writes.

## Batching

Each node writes its own objects. Every flush writes one object per event day per node, so a cluster of three nodes writes three objects per event day each time all of them flush. A node also flushes early when 50,000 records are waiting, so a busy node can write more than one object per event day within one interval. Lower flush_interval_seconds gets events into the lake sooner, at the cost of more and smaller objects.

A node holds at most 200,000 records or 128 MiB. When the lake is unreachable for long enough to fill that, new events are dropped and the status shows buffer full: Security Lake uploads are failing or too slow.

Disabling the connector, changing its settings or stopping a node writes what is buffered first, waiting up to 10 seconds.

## OCSF mapping

| OCSF field | Value |
| - | - |
| class_uid, class_name | 6003, API Activity |
| category_uid, category_name | 6, Application Activity |
| activity_id, activity_name | From the event action: 1 Create, 2 Read, 3 Update, 4 Delete, 99 for any other action with the action as its name, 0 Unknown when there is none. |
| type_uid | class_uid * 100 + activity_id, for example 600301 for a create. |
| severity_id, severity | 4 High for high events, otherwise 1 Informational. |
| status_id, status | 1 Success or 2 Failure from the event outcome, otherwise 0 Unknown. status_code and status_detail carry the failure reason when there is one. |
| time | Event time in milliseconds since the epoch. |
| duration | The event's duration, as recorded by Bifrost. |
| message | A one-line summary of the event. |
| api.operation | The Bifrost eventName, for example virtual_key.created. |
| api.service.name | Bifrost |
| api.request.uid, metadata.correlation_uid | The request ID. |
| actor.user | uid, name and type of the event initiator, such as a user or an API key. |
| actor.session.uid | The dashboard session, when the change came from one. |
| http_request | Method, path and user agent of the API request. |
| src_endpoint | Client IP and initiator host. The IP is empty when [IP omission](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md) is on. |
| resources | The event target: uid, name and type. |
| cloud.provider, cloud.region | AWS and the configured region. |
| metadata.product | Bifrost / Bifrost |
| metadata.version | 1.1.0 |
| metadata.labels | The event tags. |
| raw_data | The full Bifrost audit event as JSON, including its changes and signature. |

## Querying with Athena

Once a subscriber with query access is set up, the custom source appears as a table in the Security Lake Glue database:

```sql theme={null}
SELECT from_unixtime(time / 1000) AS event_time,
       api.operation,
       actor.user.name AS actor,
       status
FROM "amazon_security_lake_glue_db_us_east_1"."amazon_security_lake_table_us_east_1_ext_bifrost_audit_1_0"
WHERE eventday >= '20261201'
  AND severity_id = 4
ORDER BY time DESC
LIMIT 100;
```

Table names depend on your region and custom source name. Check the Glue database for the exact name.
