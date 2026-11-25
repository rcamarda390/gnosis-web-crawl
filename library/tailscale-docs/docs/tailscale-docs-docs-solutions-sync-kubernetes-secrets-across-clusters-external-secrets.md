---
title: "Sync Kubernetes secrets across clusters with External Secrets Operator"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/sync-kubernetes-secrets-across-clusters-external-secrets.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Sync Kubernetes secrets across clusters with External Secrets Operator."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-sync-kubernetes-secrets-across-clusters-external-secrets-2.md
---

# Sync Kubernetes secrets across clusters with External Secrets Operator

> Source: https://tailscale.com/docs/solutions/sync-kubernetes-secrets-across-clusters-external-secrets.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sync Kubernetes secrets across clusters with External Secrets Operator.

Last validated Mar 9, 2026

Managing secrets across multiple Kubernetes clusters is one of the harder problems in multi-cluster operations. Teams commonly resort to copying secrets between clusters manually, committing encrypted secrets to Git, or running a centralized vault that requires additional infrastructure. Each approach introduces operational burden or security risk.

[External Secrets Operator][xt-external-secrets] (ESO) solves this by synchronizing secrets from external providers into Kubernetes. Its [Kubernetes provider][xt-eso-kubernetes-provider] can read secrets directly from a remote cluster's API server, making it possible to treat one cluster as a secret source for others. The challenge is connecting ESO to those remote API servers securely.

This guide combines External Secrets Operator with the Tailscale Kubernetes Operator to sync secrets from a source cluster (the cluster that holds the canonical secrets) to one or more workload clusters over a private network. You'll configure Tailscale egress services to route traffic from ESO to the source cluster's API server, authenticated through Tailscale's [Kubernetes impersonation][docs-app-capabilities]. No secrets are stored in Git, no API servers are exposed to the internet, and adding a new workload cluster requires only a new egress service and a ClusterSecretStore.

External Secrets Operator logo and Tailscale logo side by side, representing the integration between the two tools for cross-cluster secret synchronization.

## Prerequisites

Before following this guide, make sure you have:

* Two or more Kubernetes clusters (a source cluster that holds secrets and one or more workload clusters that consume them)
* A [Tailscale account](https://login.tailscale.com/start) with [Admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) access
* The Tailscale Kubernetes Operator [installed in each cluster][docs-operator-install] with [OAuth credentials configured][docs-operator-oauth]
* The API server proxy enabled on the source cluster's operator installation
* [External Secrets Operator][xt-external-secrets] installed in each workload cluster

## Install the Tailscale Kubernetes Operator with API server proxy

Install the Tailscale Kubernetes Operator in your source cluster with the API server proxy enabled. This exposes the cluster's API server in your tailnet so that ESO in other clusters can read secrets from it.

```shell
helm upgrade --install tailscale-operator tailscale/tailscale-operator \
  --namespace=tailscale \
  --create-namespace \
  --set-string oauth.clientId=<YOUR_OAUTH_CLIENT_ID> \
  --set-string oauth.clientSecret=<YOUR_OAUTH_CLIENT_SECRET> \
  --set operatorConfig.hostname=source-k8s-operator \
  --set apiServerProxyConfig.mode=true \
  --set apiServerProxyConfig.allowImpersonation=true \
  --wait
```

The key configuration options are:

* apiServerProxyConfig.mode=true: Enables the Kubernetes API server proxy, exposing the API server in your tailnet.
* apiServerProxyConfig.allowImpersonation=true: Lets Tailscale impersonate Kubernetes users and groups on behalf of connecting clients. This is how ESO authenticates — the bearer token is not used directly.

The workload clusters also need the Tailscale Kubernetes Operator installed, but they don't require the API server proxy:

```shell
helm upgrade --install tailscale-operator tailscale/tailscale-operator \
  --namespace=tailscale \
  --create-namespace \
  --set-string oauth.clientId=<YOUR_OAUTH_CLIENT_ID> \
  --set-string oauth.clientSecret=<YOUR_OAUTH_CLIENT_SECRET> \
  --set operatorConfig.hostname=workload-k8s-operator \
  --wait
```
