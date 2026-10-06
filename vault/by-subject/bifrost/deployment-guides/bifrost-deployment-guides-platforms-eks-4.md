---
title: "Amazon Elastic Kubernetes Service: Upgrade, troubleshooting, and production"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/platforms/eks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Amazon Elastic Kubernetes Service: Upgrade, troubleshooting, and production."
relates_to: ["bifrost-deployment-guides-platforms-eks", "bifrost-deployment-guides-platforms-eks-3"]
---

# Amazon Elastic Kubernetes Service

> Source: https://docs.getbifrost.ai/deployment-guides/platforms/eks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Amazon Elastic Kubernetes Service: Upgrade, troubleshooting, and production.

## Upgrade, troubleshooting, and production

Follow the [upgrade guidance](/deployment-guides/runtime-contract#upgrade-bifrost). Common EKS-specific checks are:

```bash theme={null}
kubectl describe pod --namespace bifrost -l app.kubernetes.io/name=bifrost
kubectl get events --namespace bifrost --sort-by=.lastTimestamp
kubectl describe pvc --namespace bifrost
kubectl logs --namespace bifrost -l app.kubernetes.io/name=bifrost --tail=200
```

* Pending OSS SQLite pod: inspect PVC events, StorageClass, EBS CSI controller, and zone placement.
* `ImagePullBackOff`: verify the repository, tag, node/pod pull identity, and registry reachability.
* `/health` returns `503`: inspect Bifrost logs and verify each configured store from the pod network.
* Streaming stops at a fixed interval: inspect every ingress/proxy idle timeout and response buffering setting.
* Enterprise members are missing: verify pod-discovery RBAC and bidirectional `10101/TCP+UDP` and `10102/TCP`.

Complete the [deployment verification checklist](/deployment-guides/runtime-contract#verify-the-deployment) for database availability, backups, TLS, secrets, autoscaling, and observability. See [Enterprise clustering](/enterprise/clustering) when the deployment spans several clusters or regions.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
