---
title: "Azure Kubernetes Service: Upgrade, troubleshooting, and production"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/platforms/aks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Azure Kubernetes Service: Upgrade, troubleshooting, and production."
relates_to: ["bifrost-deployment-guides-platforms-aks", "bifrost-deployment-guides-platforms-aks-3"]
---

# Azure Kubernetes Service

> Source: https://docs.getbifrost.ai/deployment-guides/platforms/aks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Azure Kubernetes Service: Upgrade, troubleshooting, and production.

## Upgrade, troubleshooting, and production

Follow the [upgrade guidance](/deployment-guides/runtime-contract#upgrade-bifrost). Diagnose with:

```bash theme={null}
kubectl describe pod --namespace bifrost -l app.kubernetes.io/name=bifrost
kubectl get events --namespace bifrost --sort-by=.lastTimestamp
kubectl describe pvc --namespace bifrost
kubectl logs --namespace bifrost -l app.kubernetes.io/name=bifrost --tail=200
```

* Pending OSS SQLite pod: inspect the PVC, CSI driver, StorageClass, and zone/node-pool constraints.
* `ImagePullBackOff`: verify the image repository/tag and Enterprise registry token refresh.
* `/health` `503`: verify configured stores from the pod network and inspect startup logs.
* Fixed streaming cutoff: inspect all ingress, gateway, and Azure frontend timeouts/buffering.
* Missing Enterprise nodes: check pod-discovery RBAC and bidirectional cluster ports.

Complete the [deployment verification checklist](/deployment-guides/runtime-contract#verify-the-deployment) for database availability, backups, TLS, secrets, autoscaling, and monitoring. See [Enterprise clustering](/enterprise/clustering) when the deployment spans several clusters or regions.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
