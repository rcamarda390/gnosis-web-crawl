---
title: "Amazon Security Lake: Troubleshooting"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-log-connectors/security-lake.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Amazon Security Lake: Troubleshooting."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-security-lake.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-security-lake-2.md
---

# Amazon Security Lake

> Source: https://docs.getbifrost.ai/enterprise/audit-log-connectors/security-lake.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Amazon Security Lake: Troubleshooting.

## Troubleshooting

| Status or test error | Cause |
| - | - |
| put object: AWS error AccessDenied | Bifrost could not assume the role or the role cannot write to the location. Check the external ID, that the role trusts the account Bifrost runs as, that this principal has sts:AssumeRole on the role, and that location matches the custom source exactly. |
| put object: AWS error NoSuchBucket | The bucket in location does not exist. |
| put object: AWS error PermanentRedirect | region is not the bucket's region. |
| load AWS config: AWS settings could not be read | No access keys are set and the gateway host has no usable default AWS credentials. |
| external_id resolved to an empty value | The env. variable or vault secret named in config.json is not set on this node. |
