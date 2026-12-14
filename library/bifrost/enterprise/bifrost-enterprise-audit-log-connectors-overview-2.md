---
title: "Audit Log Connectors: Set up a connector in config.json"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-log-connectors/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Audit Log Connectors: Set up a connector in config.json."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-overview.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-overview-3.md
---

# Audit Log Connectors

> Source: https://docs.getbifrost.ai/enterprise/audit-log-connectors/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Audit Log Connectors: Set up a connector in config.json.

## Set up a connector in config.json

Declare connectors under audit_logs.connectors. Each entry takes the connector type, enabled, and a config object with the same fields as the dashboard form.

```json theme={null}
{
  "audit_logs": {
    "hmac_key": "env.AUDIT_HMAC_KEY",
    "connectors": [
      {
        "type": "splunk",
        "enabled": true,
        "config": {
          "endpoint": "https://splunk.example.com:8088",
          "token": "env.SPLUNK_HEC_TOKEN",
          "index": "bifrost_audit"
        }
      },
      {
        "type": "securitylake",
        "enabled": true,
        "config": {
          "location": "s3://aws-security-data-lake-us-east-1-abcd1234/ext/bifrost-audit/1.0/",
          "region": "us-east-1",
          "account_id": "123456789012",
          "role_arn": "arn:aws:iam::123456789012:role/AmazonSecurityLake-Provider-bifrost-audit",
          "external_id": "env.SECURITY_LAKE_EXTERNAL_ID"
        }
      }
    ]
  }
}
```

| Field | Type | Description |
| - | - | - |
| type | string | splunk, sumologic or securitylake. Each type may appear once. |
| enabled | boolean | When false, the connector is saved but sends nothing. |
| config | object | The connector's settings. See the [Splunk](by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-splunk.md), [Sumo Logic](by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-sumo-logic.md) and [Security Lake](by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-security-lake.md) pages. |

Secret fields accept a literal value, an env.NAME reference, or a vault. path when [secret management](by-subject/bifrost/enterprise/bifrost-enterprise-secret-management.md) is set up. Bifrost resolves references each time it loads the connector, so rotating the environment variable or vault secret takes effect on the next restart.

Bifrost reads audit_logs.connectors at startup and writes each entry to its config store.

## Set up a connector in config.json (cont. 1)

* An entry is written when it is new or when its text in the file changed since the last startup. If an admin edits the same connector in the dashboard and the file stays the same, the dashboard edit survives restarts.
* Connectors that are only in the dashboard are kept, unless config.json is the source of truth for your deployment. In that case the file always wins and connectors missing from it are removed.
* An invalid entry is logged and skipped. Bifrost still starts, and the connector keeps its previous settings.

When a connector comes from config.json, its dashboard page says so. It also notes when someone has since changed it in the dashboard, and when config.json is the source of truth and dashboard edits will be overwritten at the next restart.
