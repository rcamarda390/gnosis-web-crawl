---
title: "Google Kubernetes Engine: Upgrade, troubleshooting, and production"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/platforms/gke.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Google Kubernetes Engine: Upgrade, troubleshooting, and production."
relates_to: ["bifrost-deployment-guides-platforms-gke", "bifrost-deployment-guides-platforms-gke-3"]
---

# Google Kubernetes Engine

> Source: https://docs.getbifrost.ai/deployment-guides/platforms/gke.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Google Kubernetes Engine: Upgrade, troubleshooting, and production.

## Upgrade, troubleshooting, and production

Follow the [upgrade guidance](/deployment-guides/runtime-contract#upgrade-bifrost). Diagnose with:

```bash theme={null}
kubectl describe pod --namespace bifrost -l app.kubernetes.io/name=bifrost
kubectl get events --namespace bifrost --sort-by=.lastTimestamp
kubectl describe pvc --namespace bifrost
kubectl logs --namespace bifrost -l app.kubernetes.io/name=bifrost --tail=200
```

* Unschedulable OSS SQLite pod: inspect StorageClass, PVC events, zone constraints, and Autopilot policy messages.
* `ImagePullBackOff`: verify image repository/tag and Enterprise pull-secret refresh.
* `/health` `503`: test every configured store from the pod network.
* Fixed streaming cutoff: inspect GKE/backend/proxy timeout and buffering configuration.
* Missing Enterprise members: verify RBAC and all three internal port/protocol rules.

Complete the [deployment verification checklist](/deployment-guides/runtime-contract#verify-the-deployment) for database availability, backups, TLS, secrets, autoscaling, and observability. See [Enterprise clustering](/enterprise/clustering) when the deployment spans several clusters or regions.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
