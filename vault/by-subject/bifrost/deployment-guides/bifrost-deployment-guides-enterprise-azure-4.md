---
title: "Azure Deployment: Summary"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/enterprise/azure.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Azure Deployment: Summary."
relates_to: ["bifrost-deployment-guides-enterprise-azure", "bifrost-deployment-guides-enterprise-azure-3"]
---

# Azure Deployment

> Source: https://docs.getbifrost.ai/deployment-guides/enterprise/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Azure Deployment: Summary.

## Summary

| Component | Value |
| - | - |
| Registry | GCP Artifact Registry |
| Authentication | Azure WIF -> GCP WIF -> GCP SA |
| Token Lifetime | 60 minutes (auto-refreshed every 30 min) |
| Secret Name | `ar-pull-secret` |

## Next Steps

* Configure [Bifrost settings](/quickstart/gateway/setting-up) for your use case
* Set up [observability](/features/observability/default) for monitoring
* Enable [clustering](/enterprise/clustering) for high availability

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
