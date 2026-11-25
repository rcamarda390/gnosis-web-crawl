---
title: "Manage multi-cluster Kubernetes deployments with ArgoCD"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/manage-multi-cluster-kubernetes-deployments-argocd.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Manage multi-cluster Kubernetes deployments with ArgoCD."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-manage-multi-cluster-kubernetes-deployments-argocd-2.md
---

# Manage multi-cluster Kubernetes deployments with ArgoCD

> Source: https://tailscale.com/docs/solutions/manage-multi-cluster-kubernetes-deployments-argocd.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage multi-cluster Kubernetes deployments with ArgoCD.

Last validated Jan 5, 2026

## Introduction

Managing Kubernetes deployments across multiple clusters is a common challenge for DevOps teams scaling their infrastructure. Whether you're running clusters in different regions for redundancy, separating development and production environments, or managing edge deployments, [ArgoCD][xt-argocd] provides powerful multi-cluster GitOps capabilities. However, connecting ArgoCD to remote clusters typically requires complex networking setup, VPN configurations, or exposing Kubernetes API servers to the internet.

This guide shows you how to solve this problem using Tailscale's private network. You'll configure the Tailscale Kubernetes Operator to securely expose Kubernetes API servers across multiple clusters, enabling ArgoCD to manage deployments without the complexity of traditional networking approaches. By the end of this guide, you'll have a secure, scalable multi-cluster setup that eliminates the need for complex firewall rules or VPN infrastructure.

You'll accomplish this by installing the Tailscale Kubernetes Operator in each cluster, configuring secure API server proxies, and setting up ArgoCD to communicate with remote clusters through Tailscale's encrypted mesh network. This approach provides better security than exposing API servers publicly while being significantly easier to manage than traditional VPN solutions.

Architecture diagram showing ArgoCD in a control cluster connecting to multiple Kubernetes clusters through Tailscale's private network. Each cluster has a Tailscale operator with API server proxy enabled, enabling secure communication across the tailnet.

## Prerequisites

* Multiple Kubernetes clusters (development, staging, production, or regional clusters)
* A [Tailscale account](https://login.tailscale.com/start) with [Admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) access
* The Tailscale Kubernetes Operator [installed in each cluster][docs-operator-install]
* ArgoCD installed in your control cluster (the cluster from which you'll manage deployments)
* [OAuth credentials configured][docs-operator-install] for the Tailscale Kubernetes Operator

## Install the Tailscale Kubernetes Operator with API server proxy

The first step is to install the Tailscale Kubernetes Operator in each cluster with API server proxy capabilities enabled. This creates a secure tunnel that lets ArgoCD communicate with remote Kubernetes API servers through Tailscale's private network.

You'll need to install the operator in each cluster you plan to manage, including the cluster where ArgoCD is running. Each installation requires a unique hostname to distinguish between clusters in your Tailscale network (known as a tailnet).

Use the following [Helm][xt-helm] command to install the Tailscale Kubernetes Operator in your first cluster:

```shell
helm upgrade --install tailscale-operator tailscale/tailscale-operator \
  --namespace=tailscale \
  --create-namespace \
  --set-string oauth.clientId=<YOUR_OAUTH_CLIENT_ID> \
  --set-string oauth.clientSecret=<YOUR_OAUTH_CLIENT_SECRET> \
  --set operatorConfig.hostname=cluster1-k8s-operator \
  --set apiServerProxyConfig.mode=true \
  --wait
```

The key configuration options for multi-cluster management are:

* operatorConfig.hostname: Creates a unique identifier for this cluster in your tailnet (for example, cluster1-k8s-operator, staging-k8s-operator, or prod-k8s-operator).
* apiServerProxyConfig.mode=true: Enables the Kubernetes API server proxy, enabling secure remote access to the cluster's API server.

Repeat this installation for each cluster you plan to manage, ensuring each has a unique hostname:

```shell
helm upgrade --install tailscale-operator tailscale/tailscale-operator \
  --namespace=tailscale \
  --create-namespace \
  --set-string oauth.clientId=<YOUR_OAUTH_CLIENT_ID> \
  --set-string oauth.clientSecret=<YOUR_OAUTH_CLIENT_SECRET> \
  --set operatorConfig.hostname=cluster2-k8s-operator \
  --set apiServerProxyConfig.mode=true \
  --wait
```

This installation creates a secure entry point for each cluster that ArgoCD can use to deploy and manage applications across your infrastructure.
