---
title: "Sync Kubernetes secrets across clusters with External Secrets Operator: Create RBAC for the impersonated group on the so"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/sync-kubernetes-secrets-across-clusters-external-secrets.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Sync Kubernetes secrets across clusters with External Secrets Operator: Create RBAC for the impersonated group on the so."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-sync-kubernetes-secrets-across-clusters-external-secrets.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-sync-kubernetes-secrets-across-clusters-external-secrets-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-sync-kubernetes-secrets-across-clusters-external-secrets-4.md
---

# Sync Kubernetes secrets across clusters with External Secrets Operator

> Source: https://tailscale.com/docs/solutions/sync-kubernetes-secrets-across-clusters-external-secrets.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sync Kubernetes secrets across clusters with External Secrets Operator: Create RBAC for the impersonated group on the so.

## Create RBAC for the impersonated group on the source cluster (cont. 1)

> Note:
>
> For tighter security, use a namespaced Role and RoleBinding instead of ClusterRole to restrict access to specific namespaces. For example, to restrict ESO to only read secrets from the default namespace:
>
> ```yaml
> apiVersion: rbac.authorization.k8s.io/v1
> kind: Role
> metadata:
>   name: external-secrets-reader
>   namespace: default
> rules:
>   - apiGroups: [""]
>     resources: ["secrets"]
>     verbs: ["get", "list", "watch"]
>   - apiGroups: ["authorization.k8s.io"]
>     resources: ["selfsubjectrulesreviews"]
>     verbs: ["create"]
> ---
> apiVersion: rbac.authorization.k8s.io/v1
> kind: RoleBinding
> metadata:
>   name: external-secrets-reader
>   namespace: default
> subjects:
>   - kind: Group
>     name: tailscale:external-secrets
>     apiGroup: rbac.authorization.k8s.io
> roleRef:
>   kind: Role
>   name: external-secrets-reader
>   apiGroup: rbac.authorization.k8s.io
> ```

## Create a Tailscale egress service in the workload cluster

In each workload cluster, create a Kubernetes Service that routes traffic to the source cluster's API server through Tailscale. This egress service gives ESO a stable in-cluster hostname to reach the remote API server.

```yaml
apiVersion: v1
kind: Service
metadata:
  name: source-k8s-operator
  annotations:
    tailscale.com/tailnet-fqdn: source-k8s-operator.<YOUR_TAILNET_NAME>.ts.net
    tailscale.com/proxy-group: <YOUR_PROXY_GROUP>
spec:
  externalName: placeholder
  type: ExternalName
  ports:
  - name: https
    port: 443
    protocol: TCP
```

Replace <YOUR_TAILNET_NAME> with your tailnet's [MagicDNS][docs-magicdns] domain and <YOUR_PROXY_GROUP> with the name of your [proxy group][docs-proxy-group]. The Tailscale Kubernetes Operator automatically provisions this service and routes traffic to the source cluster through the tailnet.

Apply this to your workload cluster in the namespace where the Tailscale operator manages egress services (typically tailscale):

```shell
kubectl apply -f egress-service.yaml -n tailscale
```

The operator creates a backing ClusterIP service that pods in the workload cluster can use to reach the source cluster's API server. Pods anywhere in the cluster can resolve the MagicDNS hostname source-k8s-operator.<YOUR_TAILNET_NAME>.ts.net to this ClusterIP address.

## Set up DNS resolution for MagicDNS

The ClusterSecretStore uses a [MagicDNS][docs-magicdns] hostname (for example, source-k8s-operator.<YOUR_TAILNET_NAME>.ts.net) as the server URL. For ESO pods to resolve this hostname to the egress service's ClusterIP, you need to configure DNS resolution for .ts.net domains inside the cluster.

Create a DNSConfig resource in each workload cluster. This deploys a [Tailscale nameserver][docs-dns-nameserver] that resolves .ts.net hostnames:

```yaml
apiVersion: tailscale.com/v1alpha1
kind: DNSConfig
metadata:
  name: ts-dns
spec:
  nameserver:
    image:
      tag: unstable
```

Apply this to your workload cluster:

```shell
kubectl apply -f dns-config.yaml
```

Get the IP address of the Tailscale nameserver:

```shell
kubectl get dnsconfig ts-dns -o jsonpath='{.status.nameserverStatus.ip}'
```

Make a note of the IP address returned (for example, 100.64.0.4 or 10.100.124.196). Update your CoreDNS configuration to forward .ts.net queries to the Tailscale nameserver:

```shell
kubectl edit configmap coredns -n kube-system
```

Add the following block to the Corefile section, replacing <TAILSCALE_NAMESERVER_IP> with the IP address you noted:

```text
ts.net:53 {
    errors
    cache 30
    forward . <TAILSCALE_NAMESERVER_IP>
}
```

> Warning:
>
> This step is required. Without it, ESO cannot resolve the .ts.net MagicDNS hostname in the ClusterSecretStore server URL, and the store will fail to connect.
