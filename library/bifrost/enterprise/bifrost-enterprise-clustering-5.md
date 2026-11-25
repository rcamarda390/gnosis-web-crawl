---
title: "Clustering: Service Discovery Methods"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Clustering: Service Discovery Methods."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-4.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-6.md
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Clustering: Service Discovery Methods.

## Service Discovery Methods

Bifrost supports 6 service discovery methods to fit any infrastructure. Choose based on your deployment environment:

> [card] Kubernetes
>
> Native K8s pod discovery via label selectors

> [card] Consul
>
> HashiCorp Consul service mesh integration

> [card] etcd
>
> etcd-based distributed discovery

> [card] DNS
>
> Traditional DNS SRV record discovery

> [card] UDP Broadcast
>
> Local network broadcast discovery

> [card] mDNS
>
> Multicast DNS for local development

## Kubernetes Discovery

Best for: Kubernetes deployments with StatefulSets or Deployments

Kubernetes discovery uses the K8s API to automatically discover pods based on label selectors. This is the most common method for cloud-native deployments.

## How It Works

1. Each Bifrost pod queries the Kubernetes API for pods matching the label selector
2. Discovers pod IPs automatically as pods scale up/down
3. Works seamlessly with StatefulSets, Deployments, and DaemonSets
4. No external dependencies required

## Configuration

```json theme={null}
{
  "cluster_config": {
    "enabled": true,
    "discovery": {
      "enabled": true,
      "type": "kubernetes",
      "service_name": "bifrost-cluster",
      "k8s_namespace": "default",
      "k8s_label_selector": "app=bifrost"
    },
    "gossip": {
      "port": 10101,
      "config": {
        "timeout_seconds": 10,
        "success_threshold": 3,
        "failure_threshold": 3
      }
    }
  }
}
```

## Configuration Parameters

| Parameter | Required | Description | Example |
| - | - | - | - |
| k8s_namespace | No | Kubernetes namespace to search (if empty we pick the "default" as the namespace). If you are using a custom namespace, make sure to provide it here. | "production" |
| k8s_label_selector | Yes | Label selector for pod discovery | "app=bifrost", "app=bifrost,env=prod" |

## Kubernetes Deployment Example

> [tab] StatefulSet
>
> ```yaml theme={null}
> apiVersion: apps/v1
> kind: StatefulSet
> metadata:
>   name: bifrost
>   namespace: default
> spec:
>   serviceName: bifrost-cluster
>   replicas: 3
>   selector:
>     matchLabels:
>       app: bifrost
>   template:
>     metadata:
>       labels:
>         app: bifrost
>     spec:
>       serviceAccountName: bifrost
>       containers:
>       - name: bifrost
>         image: <enterprise_repo_base_url>/bifrost:latest
>         ports:
>         - containerPort: 8080
>           name: http
>         - containerPort: 10101
>           name: gossip
>         - containerPort: 10102
>           name: grpc
>         volumeMounts:
>         - name: config
>           mountPath: /etc/bifrost
>       volumes:
>       - name: config
>         configMap:
>           name: bifrost-config
> ---
> apiVersion: v1
> kind: ServiceAccount
> metadata:
>   name: bifrost
>   namespace: default
> ---
> apiVersion: rbac.authorization.k8s.io/v1
> kind: Role
> metadata:
>   name: bifrost-pod-reader
>   namespace: default
> rules:
> - apiGroups: [""]
>   resources: ["pods"]
>   verbs: ["get", "list", "watch"]
> ---
> apiVersion: rbac.authorization.k8s.io/v1
> kind: RoleBinding
> metadata:
>   name: bifrost-pod-reader
>   namespace: default
> subjects:
> - kind: ServiceAccount
>   name: bifrost
>   namespace: default
> roleRef:
>   kind: Role
>   name: bifrost-pod-reader
>   apiGroup: rbac.authorization.k8s.io
> ```
