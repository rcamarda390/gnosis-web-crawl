---
title: "Google Kubernetes Engine: Upgrade, troubleshooting, and production"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/platforms/gke.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Google Kubernetes Engine: Upgrade, troubleshooting, and production."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-gke.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-gke-3.md
---

# Google Kubernetes Engine

> Source: https://docs.getbifrost.ai/deployment-guides/platforms/gke.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Google Kubernetes Engine: Upgrade, troubleshooting, and production.

## Upgrade, troubleshooting, and production

Follow the [upgrade guidance](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-runtime-contract.md). Diagnose with:

```bash theme={null}
kubectl describe pod --namespace bifrost -l app.kubernetes.io/name=bifrost
kubectl get events --namespace bifrost --sort-by=.lastTimestamp
kubectl describe pvc --namespace bifrost
kubectl logs --namespace bifrost -l app.kubernetes.io/name=bifrost --tail=200
```

* Unschedulable OSS SQLite pod: inspect StorageClass, PVC events, zone constraints, and Autopilot policy messages.
* ImagePullBackOff: verify image repository/tag and Enterprise pull-secret refresh.
* /health 503: test every configured store from the pod network.
* Fixed streaming cutoff: inspect GKE/backend/proxy timeout and buffering configuration.
* Missing Enterprise members: verify RBAC and all three internal port/protocol rules.

Complete the [deployment verification checklist](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-runtime-contract.md) for database availability, backups, TLS, secrets, autoscaling, and observability. See [Enterprise clustering](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md) when the deployment spans several clusters or regions.
