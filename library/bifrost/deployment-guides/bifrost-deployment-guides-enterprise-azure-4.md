---
title: "Azure Deployment: Summary"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/enterprise/azure.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Azure Deployment: Summary."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-azure.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-azure-3.md
---

# Azure Deployment

> Source: https://docs.getbifrost.ai/deployment-guides/enterprise/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Azure Deployment: Summary.

## Summary

| Component | Value |
| - | - |
| Registry | GCP Artifact Registry |
| Authentication | Azure WIF -> GCP WIF -> GCP SA |
| Token Lifetime | 60 minutes (auto-refreshed every 30 min) |
| Secret Name | ar-pull-secret |

## Next Steps

* Configure [Bifrost settings](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up.md) for your use case
* Set up [observability](by-subject/bifrost/features/bifrost-features-observability-default.md) for monitoring
* Enable [clustering](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md) for high availability
