---
title: "Manage multi-cluster Kubernetes deployments with ArgoCD: Configure secure access with access control policies"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/manage-multi-cluster-kubernetes-deployments-argocd.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Manage multi-cluster Kubernetes deployments with ArgoCD: Configure secure access with access control policies."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-manage-multi-cluster-kubernetes-deployments-argocd.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-manage-multi-cluster-kubernetes-deployments-argocd-3.md
---

# Manage multi-cluster Kubernetes deployments with ArgoCD

> Source: https://tailscale.com/docs/solutions/manage-multi-cluster-kubernetes-deployments-argocd.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage multi-cluster Kubernetes deployments with ArgoCD: Configure secure access with access control policies.

## Configure secure access with access control policies

After installing the Tailscale Kubernetes Operator on each cluster, you need to configure Tailscale [access control policies][docs-access-control] to enable secure communication between your ArgoCD cluster and the remote Kubernetes API servers. This step ensures that only authorized components can access your clusters while maintaining the security of your infrastructure.

Without configuring access control policies through the tailnet policy file, Tailscale's default security model blocks communication between clusters, preventing ArgoCD from managing remote deployments.
The recommended best practice is to use [grants][docs-grants] for access control policies. The following grants provide fine-grained control over which services can access which clusters.

Add the following grants policy to your tailnet policy file. You can update the tailnet policy file from the [Access controls](https://console.tailscale.com/admin/acls) page of the admin console:

> Note:
>
> This grants policy uses [application capabilities][docs-app-capabilities] to provide fine-grained access control to Kubernetes clusters.

```json
{
  "grants": [
    {
      "src": ["autogroup:admin", "tag:k8s"],
      "dst": ["tag:k8s-operator"],
      "app": {
        "tailscale.com/cap/kubernetes": [
          {
            "impersonate": {
              "groups": ["system:masters"]
            }
          }
        ]
      }
    }
  ]
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

This tailnet policy file snippet provides:

* "src": Defines who can access the Kubernetes API servers. autogroup:admin lets Tailscale [Admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) users, while tag:k8s lets any device [tagged][docs-tags] with k8s (typically your ArgoCD cluster).
* "dst": Specifies which operators the source (src) can access (your API server proxies).
* "impersonate": Grants administrative access to the Kubernetes clusters, enabling ArgoCD to deploy applications and manage resources.

## Configure secure access with access control policies (cont. 1)

The system:masters group provides full administrative access to the Kubernetes clusters, which ArgoCD needs to manage deployments, create namespaces, and perform other administrative tasks.

## Set up DNS resolution for MagicDNS

To enable your ArgoCD cluster to resolve [Tailscale hostnames][docs-tailnet-names] (such as cluster1-k8s-operator.tailnet.ts.net), you need to configure DNS resolution for [MagicDNS][docs-magicdns].

> Warning:
>
> This step is required because ArgoCD needs to resolve the Tailscale hostnames to connect to remote clusters. Without correct DNS setup, ArgoCD won't connect to remote clusters because it cannot resolve the .ts.net domain names used by Tailscale for its private network.

Create a DNS configuration resource in your ArgoCD cluster:

```yaml
apiVersion: tailscale.com/v1alpha1
kind: DNSConfig
metadata:
  name: ts-dns
spec:
  nameserver:
    image:
      repo: tailscale/k8s-nameserver
      tag: unstable
```

Apply this configuration to your cluster using the [kubectl command line tool][xt-k8s-kubectl]:

```shell
kubectl apply -f dns-config.yaml
```

Get the IP address of the Tailscale nameserver. This [stub DNS resolver][docs-dns-nameserver] is automatically deployed by the Tailscale Kubernetes Operator and provides DNS resolution for .ts.net domains within your cluster:

```shell
kubectl get dnsconfig ts-dns -o jsonpath='{.status.nameserverStatus.ip}'
```

Make a note of the IP address returned (for example, 100.64.0.4 or 10.100.124.196). You'll use this IP address to configure CoreDNS.

Update your CoreDNS configuration to forward Tailscale DNS queries to the Tailscale nameserver:

```shell
kubectl edit configmap coredns -n kube-system
```

Add the following block to the Corefile section, replacing <TAILSCALE_NAMESERVER_IP> with the IP address you noted:

```yaml
ts.net:53 {
    errors
    cache 30
    forward . <TAILSCALE_NAMESERVER_IP>
}
```

This configuration ensures that your ArgoCD cluster can resolve Tailscale hostnames and establish secure connections to remote clusters.
