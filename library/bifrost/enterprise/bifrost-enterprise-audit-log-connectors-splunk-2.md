---
title: "Splunk: What Splunk receives"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-log-connectors/splunk.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Splunk: What Splunk receives."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-splunk.md
---

# Splunk

> Source: https://docs.getbifrost.ai/enterprise/audit-log-connectors/splunk.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Splunk: What Splunk receives.

## What Splunk receives

Bifrost posts batches of HEC events, gzip compressed, to /services/collector/event with the header Authorization: Splunk <token>. Each event looks like this:

```json theme={null}
{
  "time": 1796641488.156,
  "source": "bifrost",
  "sourcetype": "bifrost:audit",
  "index": "bifrost_audit",
  "host": "bifrost-prod",
  "event": {
    "id": "94025588-a0d4-4e2f-837b-6229675e3cd3",
    "typeURI": "https://getbifrost.ai/schemas/auditlog.json",
    "eventType": "activity",
    "eventTime": "2026-12-07T11:14:48.156526Z",
    "eventName": "virtual_key.created",
    "action": "create",
    "outcome": "success",
    "severity": "info",
    "initiator": { "id": "36", "typeURI": "bifrost/api_key", "name": "ci-admin-key" },
    "target": { "id": "0c0ef02c-54c6-4e38-997f-02c8b360ce74", "typeURI": "bifrost/virtual_key", "name": "team-search" },
    "observer": { "id": "gateway-0", "typeURI": "bifrost/system", "name": "bifrost-enterprise", "host": "gateway-0" },
    "changes": {
      "fields": [
        { "path": "name", "new": "team-search" },
        { "path": "is_active", "new": true }
      ]
    },
    "tags": ["governance", "virtual-keys"],
    "requestMethod": "POST",
    "requestPath": "/api/governance/virtual-keys",
    "userAgent": "curl/8.7.1",
    "requestID": "20b266b8-dc86-49b9-a4eb-627b7743e0f5",
    "authMethod": "api_key",
    "duration": 15,
    "signature": "v2:generated:944aeb0e44f3bec5eee112138e74a08ab552b6b4ced231c6964b7aaf3bca6723",
    "createdAt": "2026-12-07T11:14:48.172166Z"
  }
}
```

The event object is the same audit event the dashboard shows and the export downloads. See [What gets recorded](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md) for its fields and the [event reference](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md) for every eventName. With [IP omission](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md) on, events carry no client IP address.

## What Splunk receives (cont. 1)

The test event has eventType monitor, no eventName, the initiator system:audit_log_connector_test, the tag bifrost_connector_test, and an empty signature.

## Searching

Splunk extracts the JSON fields at search time, so you can use them directly:

```
index=bifrost_audit sourcetype="bifrost:audit" NOT tags{}=bifrost_connector_test
| stats count by eventName, outcome
```

```
index=bifrost_audit sourcetype="bifrost:audit" severity=high
| table _time, eventName, initiator.name, target.name, outcome
```

## Indexer acknowledgement

By default a batch counts as sent as soon as the HEC accepts it. With indexer_ack on, Bifrost waits for Splunk to confirm the batch was indexed:

* Every batch goes out on a channel (X-Splunk-Request-Channel), and Splunk answers with an acknowledgement ID.
* Bifrost asks /services/collector/ack once a second whether those IDs are indexed.
* A batch Splunk has not confirmed within 30 seconds is sent again, up to 3 times. After that its events count as dropped.
* Send test event waits up to 20 seconds for the test event's acknowledgement.

The HEC token must have Enable indexer acknowledgement turned on. If it does not, Splunk returns no acknowledgement ID. Bifrost then counts the batch as sent and shows an error in the connector status.

> [!NOTE]
>
> A batch sent again after the 30 second wait can reach the index twice if Splunk indexed it late. Deduplicate on the event id when an exact count matters.

## Troubleshooting

| Status or test error | Cause |
| - | - |
| destination answered 403 | The token is wrong or disabled. Splunk rejects it with 403 or 401, and Bifrost drops the batch without retrying. |
| destination answered 400 | Usually the index does not exist or the token is not allowed to write to it. |
| TLS certificate not trusted | The HEC certificate is self-signed or from a private CA. Add the CA in CA certificate. |
| HEC returned no ackId | indexer_ack is on but the token does not have indexer acknowledgement enabled. |
| Events arrive but host is the HEC address | Set Host to a name for your gateway. |
