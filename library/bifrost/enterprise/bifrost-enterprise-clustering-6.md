---
title: "Clustering: Kubernetes Deployment Example (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Clustering: Kubernetes Deployment Example (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-5.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-7.md
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Clustering: Kubernetes Deployment Example (cont. 1).

## Kubernetes Deployment Example (cont. 1)

> [tab] Deployment
>
> ```yaml theme={null}
> apiVersion: apps/v1
> kind: Deployment
> metadata:
>   name: bifrost
>   namespace: default
> spec:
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
> kind: Service
> metadata:
>   name: bifrost-cluster
>   namespace: default
> spec:
>   clusterIP: None
>   selector:
>     app: bifrost
>   ports:
>   - port: 10101
>     name: gossip
>   - port: 10102
>     name: grpc
> ```

## Troubleshooting

> [accordion] Pods not discovering each other
>
> Symptoms: Cluster shows only 1 member, pods running in isolation
>
> Solutions:
>
> * Verify ServiceAccount has RBAC permissions to list pods
> * Check label selector matches pod labels exactly
> * Ensure namespace is correct (defaults to "default")
> * Verify gossip port (10101) and gRPC port (10102) are not blocked by NetworkPolicies
> * Check logs for "error listing pods" messages

> [accordion] Permission denied errors
>
> Symptoms: "error getting kubernetes config" or "forbidden" errors
>
> Solutions:
>
> * Create ServiceAccount for Bifrost pods
> * Create Role with get, list, watch permissions on pods
> * Create RoleBinding linking ServiceAccount to Role
> * Verify RBAC is enabled in cluster

> [accordion] Cluster forms but nodes show as unhealthy
>
> Symptoms: Nodes discovered but marked as "suspect" or "dead"
>
> Solutions:
>
> * Verify gossip port (10101) and gRPC port (10102) are accessible between pods
> * Check for NetworkPolicies blocking pod-to-pod communication
> * Increase timeout_seconds in gossip config if network is slow
> * Verify pods are in Running state with kubectl get pods

## Consul Discovery

Best for: Consul service mesh environments, and environments where the Consul agent lives in a non-default datacenter, namespace, or partition (set via standard CONSUL_* environment variables - see Consul Authentication and TLS)

Consul discovery integrates with HashiCorp Consul for service registration and discovery. Ideal for environments already using Consul for service mesh or service discovery.

> [!NOTE]
>
> Consul is external infrastructure - it is not bundled with the Bifrost image and Bifrost does not run or manage a Consul agent for you. You need a reachable Consul deployment (your own, or one your organization already operates) before enabling this discovery type. Bifrost acts only as a Consul client: each node registers itself with, and queries, the Consul agent at consul_address.
