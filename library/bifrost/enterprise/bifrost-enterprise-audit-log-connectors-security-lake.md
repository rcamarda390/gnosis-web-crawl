---
title: "Amazon Security Lake"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-log-connectors/security-lake.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Amazon Security Lake."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-security-lake-2.md
---

# Amazon Security Lake

> Source: https://docs.getbifrost.ai/enterprise/audit-log-connectors/security-lake.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Amazon Security Lake.

> Write Bifrost Enterprise audit events to an Amazon Security Lake custom source as OCSF API Activity records in Parquet.

## Overview

The Security Lake connector converts each audit event to an [OCSF](https://schema.ocsf.io/) API Activity record (class 6003, OCSF 1.1.0) and writes the records as Parquet objects to an Amazon Security Lake [custom source](https://docs.aws.amazon.com/security-lake/latest/userguide/custom-sources.html). Security Lake subscribers, Amazon Athena and any OCSF-aware SIEM can then query the events alongside your other AWS security data.

See [Audit log connectors](by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-overview.md) for setup in the dashboard or config.json, secret handling and delivery status.

## How Bifrost writes to Security Lake

1. Bifrost gets AWS credentials, either the access keys you configure or the default AWS credential chain of the gateway host (instance profile, IRSA, ECS task role or environment variables).
2. It assumes the custom source's provider role with the external ID Security Lake issued.
3. It buffers records and, every flush interval, writes one Parquet object per event day to the custom source location:

```
<location>region=<region>/accountId=<account_id>/eventDay=<YYYYMMDD>/bifrost-audit-<unix ms>-<id>.parquet
```

eventDay is the UTC date of the event. Objects are written with the bucket-owner-full-control ACL, since the Security Lake account owns the bucket.

## Create the custom source

1. In the Security Lake console, open Custom sources and select Create custom source.
2. Enter a source name, for example bifrost-audit.
3. Set OCSF event class to API Activity.
4. Under AWS account with permission to write data, enter the account ID of the principal Bifrost will use, and set an External ID. Note both.
5. Choose or create the service access role, and create the source.
6. Open the new custom source and copy its Location (for example s3://aws-security-data-lake-us-east-1-abcd1234/ext/bifrost-audit/1.0/) and its Provider role ARN.

Security Lake creates the provider role. Its trust policy lets the account from step 4 assume it with the external ID, and its permissions allow writes under the custom source location.

The principal Bifrost runs as also needs permission to assume that role:

```json theme={null}
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "sts:AssumeRole",
      "Resource": "arn:aws:iam::123456789012:role/AmazonSecurityLake-Provider-bifrost-audit-us-east-1"
    }
  ]
}
```

## Configuration

Amazon Security Lake connector form

| Field | Dashboard label | Required | Description |
| - | - | - | - |
| location | Custom source location | Yes | The custom source location, an s3://bucket/prefix/ URI. |
| region | Region | Yes | The Security Lake region, for example us-east-1. Also written to the region= partition and to cloud.region on every record. |
| account_id | Account ID | Yes | The 12-digit account ID entered for the custom source in step 4. Written to the accountId= partition. Bifrost does not check it against the role, so a typo sends objects to the wrong partition. |
| role_arn | Provider role ARN | Yes | The custom source's provider role. |
| external_id | External ID | Yes | The external ID from step 4. Secret. |
| access_key_id | Access key ID | No | Static credentials for the principal that assumes the role. Set both keys or neither. Secret. |
| secret_access_key | Secret access key | No | See access_key_id. Secret. |
| flush_interval_seconds | Flush interval | No | How often each node writes an object. Default 300, minimum 60, maximum 86400. |
| high_severity_only | High severity only | No | Forward only high severity events. See [Only high severity events](by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-overview.md). |

Leave both access keys empty to use the default AWS credential chain. That is the better choice on EKS, ECS and EC2, where the gateway already has a role and no long-lived keys need to be stored.
