---
title: "Amazon Elastic Kubernetes Service: Upgrade, troubleshooting, and production"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/platforms/eks.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Amazon Elastic Kubernetes Service: Upgrade, troubleshooting, and production."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-eks.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-eks-3.md
---

# Amazon Elastic Kubernetes Service

> Source: https://docs.getbifrost.ai/deployment-guides/platforms/eks.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Elastic Kubernetes Service: Upgrade, troubleshooting, and production.

## Upgrade, troubleshooting, and production

Follow the [upgrade guidance](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-runtime-contract.md). Common EKS-specific checks are:

```bash theme={null}
kubectl describe pod --namespace bifrost -l app.kubernetes.io/name=bifrost
kubectl get events --namespace bifrost --sort-by=.lastTimestamp
kubectl describe pvc --namespace bifrost
kubectl logs --namespace bifrost -l app.kubernetes.io/name=bifrost --tail=200
```

* Pending OSS SQLite pod: inspect PVC events, StorageClass, EBS CSI controller, and zone placement.
* ImagePullBackOff: verify the repository, tag, node/pod pull identity, and registry reachability.
* /health returns 503: inspect Bifrost logs and verify each configured store from the pod network.
* Streaming stops at a fixed interval: inspect every ingress/proxy idle timeout and response buffering setting.
* Enterprise members are missing: verify pod-discovery RBAC and bidirectional 10101/TCP+UDP and 10102/TCP.

Complete the [deployment verification checklist](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-runtime-contract.md) for database availability, backups, TLS, secrets, autoscaling, and observability. See [Enterprise clustering](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md) when the deployment spans several clusters or regions.
