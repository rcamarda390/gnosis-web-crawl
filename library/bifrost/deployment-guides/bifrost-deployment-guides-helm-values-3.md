---
title: "Values Reference: Service Account"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/values.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Values Reference: Service Account."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values-4.md
---

# Values Reference

> Source: https://docs.getbifrost.ai/deployment-guides/helm/values.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Values Reference: Service Account.

## Service Account

| Parameter | Description | Default |
| - | - | - |
| serviceAccount.create | Create a dedicated service account | true |
| serviceAccount.annotations | Annotations (e.g. for IRSA, Workload Identity) | {} |
| serviceAccount.name | Override the generated name | "" |

## Pod Scheduling

```yaml theme={null}
# Spread replicas across nodes
affinity:
  podAntiAffinity:
    requiredDuringSchedulingIgnoredDuringExecution:
      - labelSelector:
          matchLabels:
            app.kubernetes.io/name: bifrost
        topologyKey: kubernetes.io/hostname

# Pin to specific node pool
nodeSelector:
  node-type: ai-workload

# Tolerate GPU taints
tolerations:
  - key: "gpu"
    operator: "Equal"
    value: "true"
    effect: "NoSchedule"
```

Spreading replicas across zones and nodes

topologySpreadConstraints is rendered into the Bifrost pod spec (Deployment or StatefulSet) to spread replicas across nodes or zones, which reduces the chance that losing one takes every replica down. Unlike a required pod anti-affinity rule, it still lets you run more replicas than you have nodes. It does not guarantee a spread: ScheduleAnyway only prefers one, and DoNotSchedule without minDomains can still place every replica in the only eligible domain.

```yaml theme={null}
topologySpreadConstraints:
  # Hard rule: zone replica counts may differ by at most 1. A pod stays Pending rather than break it.
  - maxSkew: 1
    topologyKey: topology.kubernetes.io/zone
    whenUnsatisfiable: DoNotSchedule
  # Soft rule: prefer spreading across nodes, but never block scheduling.
  - maxSkew: 1
    topologyKey: kubernetes.io/hostname
    whenUnsatisfiable: ScheduleAnyway
```

## Pod Scheduling (cont. 1)

| Field | Description |
| - | - |
| maxSkew | Maximum difference in Bifrost pods between any two domains (required, at least 1) |
| topologyKey | Node label that defines a domain, e.g. topology.kubernetes.io/zone or kubernetes.io/hostname (required) |
| whenUnsatisfiable | DoNotSchedule keeps the pod Pending rather than break the skew; ScheduleAnyway only prefers spreading (required) |
| labelSelector | Pods counted per domain. Omit it and the chart fills in this release's server pod labels, so only Bifrost's own replicas are counted. An explicit selector, including {} (every pod in the namespace), is kept as written |
| minDomains | Minimum number of eligible domains. Requires whenUnsatisfiable: DoNotSchedule; the chart rejects it with ScheduleAnyway |
| matchLabelKeys, nodeAffinityPolicy, nodeTaintsPolicy | Passed through unchanged; see the [Kubernetes docs](https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/) |

> [!NOTE]
>
> With DoNotSchedule, a domain whose nodes are cordoned or tainted still counts toward the skew (the default nodeTaintsPolicy: Ignore), so scaling up can leave pods Pending. Use ScheduleAnyway, or set nodeTaintsPolicy: Honor, when that is not what you want.

## Extra Environment Variables

Three ways to inject env vars:

```yaml theme={null}
# Inline key/value pairs
env:
  - name: HTTP_PROXY
    value: "http://proxy.corp.example.com:3128"

# Map syntax (appended after env)
extraEnv:
  NO_PROXY: "169.254.169.254,10.0.0.0/8"

# Bulk-load from existing Secrets or ConfigMaps
envFrom:
  - secretRef:
      name: my-corp-secrets
  - configMapRef:
      name: my-app-config
```

## Init Containers

```yaml theme={null}
initContainers:
  - name: wait-for-db
    image: busybox:1.35
    command: ["sh", "-c", "until nc -z postgres-svc 5432; do sleep 2; done"]
```
