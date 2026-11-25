---
title: "Manage multi-cluster Kubernetes deployments with ArgoCD: Create egress services for remote clusters"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/manage-multi-cluster-kubernetes-deployments-argocd.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Manage multi-cluster Kubernetes deployments with ArgoCD: Create egress services for remote clusters."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-manage-multi-cluster-kubernetes-deployments-argocd.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-manage-multi-cluster-kubernetes-deployments-argocd-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-manage-multi-cluster-kubernetes-deployments-argocd-4.md
---

# Manage multi-cluster Kubernetes deployments with ArgoCD

> Source: https://tailscale.com/docs/solutions/manage-multi-cluster-kubernetes-deployments-argocd.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage multi-cluster Kubernetes deployments with ArgoCD: Create egress services for remote clusters.

## Create egress services for remote clusters

In your ArgoCD cluster, you need to create Kubernetes services that point to the Tailscale hostnames of your remote clusters. These services act as connection points that ArgoCD can use to communicate with remote Kubernetes API servers.

These egress services use [Tailscale's service discovery][docs-services] capabilities to route traffic to the correct cluster through the tailnet automatically.

Create a service for each remote cluster you plan to manage. Here's an example for two clusters:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: cluster1-k8s-operator
  annotations:
    tailscale.com/tailnet-fqdn: cluster1-k8s-operator.<YOUR_TAILNET_NAME>.ts.net
spec:
  externalName: placeholder
  type: ExternalName
  ports:
  - name: https
    port: 443
    protocol: TCP
---
apiVersion: v1
kind: Service
metadata:
  name: cluster2-k8s-operator
  annotations:
    tailscale.com/tailnet-fqdn: cluster2-k8s-operator.<YOUR_TAILNET_NAME>.ts.net
spec:
  externalName: placeholder
  type: ExternalName
  ports:
  - name: https
    port: 443
    protocol: TCP
```

Replace <YOUR_TAILNET_NAME> with your tailnet's MagicDNS domain. For example, if your tailnet is example.ts.net, the fully qualified domain name ([FQDN][xt-wiki-fqdn]) would be cluster1-k8s-operator.example.ts.net.

Apply these services to your ArgoCD cluster:

```shell
kubectl apply -f cluster-services.yaml
```

The Tailscale Kubernetes Operator automatically updates these services to point to the correct IP addresses of your remote clusters, enabling seamless communication through your tailnet.

## Generate kubeconfig for remote clusters

ArgoCD needs [kubeconfig files][xt-k8s-kubeconfig] to authenticate with remote clusters. The [Tailscale CLI][docs-cli] provides a way to generate these configurations using the Tailscale hostnames you've set up.

Generate kubeconfig entries for each remote cluster:

```shell
tailscale configure kubeconfig cluster1-k8s-operator.<YOUR_TAILNET_NAME>.ts.net
```

```shell
tailscale configure kubeconfig cluster2-k8s-operator.<YOUR_TAILNET_NAME>.ts.net
```

These commands add cluster configurations to your local kubeconfig file, enabling kubectl and ArgoCD to authenticate with remote clusters through Tailscale's secure network.

The generated kubeconfig entries include the necessary certificates and authentication tokens that ArgoCD needs to manage deployments across clusters.

## Add clusters to ArgoCD

The final step is to register your remote clusters with ArgoCD so it can begin managing deployments across your infrastructure. ArgoCD uses the kubeconfig entries you generated to establish secure connections to each cluster.

Add each remote cluster to ArgoCD:

```shell
argocd cluster add cluster1-k8s-operator.<YOUR_TAILNET_NAME>.ts.net --grpc-web
```

```shell
argocd cluster add cluster2-k8s-operator.<YOUR_TAILNET_NAME>.ts.net --grpc-web
```

The --grpc-web flag ensures compatibility with ArgoCD's web interface and API server communication over the secure Tailscale network.

Verify that your clusters are successfully registered:

```shell
argocd cluster list
```

You should notice all your clusters listed with their Tailscale hostnames and connection status. ArgoCD can now deploy applications to any of these clusters using GitOps workflows.
