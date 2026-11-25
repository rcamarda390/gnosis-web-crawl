---
title: "Troubleshooting"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Troubleshooting."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-troubleshooting-2.md
---

# Troubleshooting

> Source: https://docs.getbifrost.ai/deployment-guides/helm/troubleshooting.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting.

> Diagnose and fix common issues with Bifrost Helm deployments - pods, database, ingress, secrets, PVCs, and performance

This page covers the most common problems encountered when deploying Bifrost with Helm, along with diagnostic commands and fixes.

## Quick diagnostics

```bash theme={null}
# Show pod status
kubectl get pods -l app.kubernetes.io/name=bifrost

# Show pod events (most useful first step)
kubectl describe pod -l app.kubernetes.io/name=bifrost

# Show pod logs (use --previous if the pod has already crashed)
kubectl logs -l app.kubernetes.io/name=bifrost
kubectl logs -l app.kubernetes.io/name=bifrost --previous
```

## Image pull errors (ErrImagePull / ImagePullBackOff)

```bash theme={null}
# Check which image is being pulled
kubectl describe pod -l app.kubernetes.io/name=bifrost | grep "Image:"

# Verify imagePullSecrets are attached
kubectl get pod -l app.kubernetes.io/name=bifrost -o jsonpath='{.items[0].spec.imagePullSecrets}'

# Test secret manually
kubectl get secret <pull-secret-name> -o jsonpath='{.data.\.dockerconfigjson}' | base64 -d | jq .
```

Common causes:

* image.tag not set - the chart requires it; the pod will not start without it
* Pull secret missing or expired (ECR tokens expire after 12 hours)
* Incorrect image.repository for enterprise registry

```bash theme={null}
# Fix: set the correct tag
helm upgrade bifrost bifrost/bifrost --reuse-values --set image.tag=v1.4.11
```

## PVC not binding (Pending)

```bash theme={null}
# Check PVC status
kubectl get pvc -l app.kubernetes.io/instance=bifrost

# Show binding events
kubectl describe pvc -l app.kubernetes.io/instance=bifrost
```

Common causes:

* No Persistent Volume provisioner in the cluster
* storageClass set to a class that doesn't exist
* ReadWriteOnce access mode with multiple replicas (SQLite PVCs are single-node)

```bash theme={null}
# List available storage classes
kubectl get storageclass

# Fix: pin to a valid storage class
helm upgrade bifrost bifrost/bifrost \
  --reuse-values \
  --set storage.persistence.storageClass=standard
```

## ConfigMap / Secret errors

```bash theme={null}
# View the generated ConfigMap (contains rendered config.json)
kubectl get configmap bifrost-config -o yaml

# View secrets the pod depends on
kubectl get secret -l app.kubernetes.io/instance=bifrost

# Decode a specific secret value
kubectl get secret bifrost-encryption -o jsonpath='{.data.key}' | base64 -d
```

## CrashLoopBackOff

```bash theme={null}
# Get last log lines before the crash
kubectl logs -l app.kubernetes.io/name=bifrost --previous --tail=50

# Common causes shown in logs:
# "encryption key is not initialized" → no key provided; optional, but data will be stored in plaintext
# "failed to connect to database" → see Database section below
# "image.tag is required" → set image.tag in values
```
