---
title: "Cluster Mode & HA: Peer Discovery"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/cluster.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Cluster Mode & HA: Peer Discovery."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-cluster.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-cluster-3.md
---

# Cluster Mode & HA

> Source: https://docs.getbifrost.ai/deployment-guides/helm/cluster.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Cluster Mode & HA: Peer Discovery.

## Peer Discovery

Bifrost uses a gossip protocol (memberlist) for peer-to-peer state sync. Configure how peers find each other:

> [!NOTE]
>
> For consul, etcd, and udp discovery, set bifrost.cluster.discovery.serviceName so nodes register/discover under a stable service identity.

> [tab] Kubernetes (Recommended)
>
> Bifrost queries the Kubernetes API to find other Bifrost pods by label selector. No static peer list needed - works with HPA.
>
> ```yaml theme={null}
> bifrost:
>   cluster:
>     enabled: true
>     discovery:
>       enabled: true
>       type: kubernetes
>       k8sNamespace: "default"           # namespace where Bifrost runs
>       k8sLabelSelector: "app.kubernetes.io/name=bifrost"
>     gossip:
>       port: 7946
> ```
>
> The service account needs permission to list pods:
>
> ```yaml theme={null}
> serviceAccount:
>   create: true
>   annotations: {}
> ```
>
> ```bash theme={null}
> # Create a ClusterRole and binding for pod discovery (apply once)
> kubectl apply -f - <<'EOF'
> apiVersion: rbac.authorization.k8s.io/v1
> kind: Role
> metadata:
>   name: bifrost-pod-discovery
>   namespace: default
> rules:
>   - apiGroups: [""]
>     resources: ["pods"]
>     verbs: ["list", "get", "watch"]
> ---
> apiVersion: rbac.authorization.k8s.io/v1
> kind: RoleBinding
> metadata:
>   name: bifrost-pod-discovery
>   namespace: default
> subjects:
>   - kind: ServiceAccount
>     name: bifrost
>     namespace: default
> roleRef:
>   kind: Role
>   name: bifrost-pod-discovery
>   apiGroup: rbac.authorization.k8s.io
> EOF
> ```
>
> ```bash theme={null}
> helm install bifrost bifrost/bifrost -f cluster-k8s-discovery-values.yaml
> ```

## Peer Discovery (cont. 1)

> [tab] DNS
>
> Uses a headless service DNS name to resolve peer IPs. Works well with StatefulSets (predictable pod DNS names).
>
> ```yaml theme={null}
> bifrost:
>   cluster:
>     enabled: true
>     discovery:
>       enabled: true
>       type: dns
>       dnsNames:
>         - "bifrost-headless.default.svc.cluster.local"
>     gossip:
>       port: 7946
> ```
>
> The chart automatically creates a headless service (bifrost-headless) when cluster mode is enabled with a StatefulSet. For Deployments, create it manually:
>
> ```bash theme={null}
> kubectl apply -f - <<'EOF'
> apiVersion: v1
> kind: Service
> metadata:
>   name: bifrost-headless
> spec:
>   clusterIP: None
>   selector:
>     app.kubernetes.io/name: bifrost
>   ports:
>     - name: gossip
>       port: 7946
>       protocol: TCP
> EOF
> ```
>
> ```bash theme={null}
> helm install bifrost bifrost/bifrost -f cluster-dns-discovery-values.yaml
> ```

> [tab] Static Peers
>
> Enumerate peer addresses explicitly. Use when discovery mechanisms are unavailable or you want deterministic membership.
>
> ```yaml theme={null}
> bifrost:
>   cluster:
>     enabled: true
>     peers:
>       - "bifrost-0.bifrost-headless.default.svc.cluster.local:7946"
>       - "bifrost-1.bifrost-headless.default.svc.cluster.local:7946"
>       - "bifrost-2.bifrost-headless.default.svc.cluster.local:7946"
>     gossip:
>       port: 7946
> ```
>
> > [!NOTE]
> >
> > Static peers require StatefulSet pod names to be stable. This approach doesn't adapt to HPA-driven scaling - use Kubernetes or DNS discovery for dynamic replica counts.

> [tab] Consul
>
> ```yaml theme={null}
> bifrost:
>   cluster:
>     enabled: true
>     discovery:
>       enabled: true
>       type: consul
>       serviceName: "bifrost-cluster"
>       consulAddress: "consul.consul.svc.cluster.local:8500"
>     gossip:
>       port: 7946
> ```
>
> ```bash theme={null}
> helm install bifrost bifrost/bifrost -f cluster-consul-discovery-values.yaml
> ```
