---
title: "In-VPC Deployments: Cost Optimization"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/invpc-deployments.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use In-VPC Deployments: Cost Optimization."
relates_to: ["bifrost-enterprise-invpc-deployments"]
---

# In-VPC Deployments

> Source: https://docs.getbifrost.ai/enterprise/invpc-deployments.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use In-VPC Deployments: Cost Optimization.

## Cost Optimization

### Resource Sizing

* **Development**: 2 vCPU, 4GB RAM minimum
* **Production**: 4+ vCPU, 8GB+ RAM recommended
* **High Availability**: Multi-zone deployment with load balancing

### Scaling Strategies

* **Horizontal Pod Autoscaling**: Based on CPU/memory utilization
* **Vertical Pod Autoscaling**: Automatic resource adjustment
* **Cluster Autoscaling**: Node pool expansion/contraction

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
