---
title: "Install the Tailscale Kubernetes Operator"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes-operator/install-operator.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Install the Tailscale Kubernetes Operator."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-install-operator-2.md
---

# Install the Tailscale Kubernetes Operator

> Source: https://tailscale.com/docs/kubernetes-operator/install-operator.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Install the Tailscale Kubernetes Operator.

Last validated Jun 5, 2026

This guide explains setting up the Tailscale Kubernetes Operator in your cluster. You will configure access control tags, create OAuth credentials, and install the operator using Helm or static manifests.

If you prefer not to use OAuth credentials, you can instead [install the operator using workload identity federation][docs-k8s-workload-identity].

## Prerequisites

For known compatibility issues, refer to our [compatibility guide][docs-k8s-compatibility].

Before you begin, ensure you have the following:

* A Kubernetes cluster.
* Access to the [Access controls](https://console.tailscale.com/admin/acls/file) and [Trust credentials](https://console.tailscale.com/admin/settings/trust-credentials) pages of the admin console.
* Familiarity with [tags][docs-tags] and [OAuth client credentials][docs-oauth-clients].

## Configure tags and OAuth credentials

Before installing the operator, you need to create tags and an OAuth client for the operator to use.

1. In your [Access controls](https://console.tailscale.com/admin/acls/file), add the following under the tagOwners section:

   ```json
   "tagOwners": {
     "tag:k8s-operator": [],
     "tag:k8s": ["tag:k8s-operator"],
   }
   ```

   This will:

   * Create the [tags][docs-tags] tag:k8s-operator and tag:k8s.
   * Make tag:k8s-operator an owner of tag:k8s (so the operator can manage devices with tag:k8s).

   \[Missing snippet: visual\_policy\_editor.mdx]

2. [Create an OAuth client][docs-oauth-clients-setup] in the [Trust credentials](https://console.tailscale.com/admin/settings/trust-credentials) page of the admin console. Create the client with write scope for:

   * General/Services (with tag:k8s-operator)
   * Devices/Core (with tag:k8s-operator)
   * Keys/Auth Keys (with tag:k8s-operator)

The operator uses these credentials to manage devices via the [Tailscale API][docs-api] and to create [auth keys][docs-auth-keys] for itself and the devices it manages.

## Install the operator

A default operator installation creates:

* A "tailscale" Namespace.
* An "operator" Deployment.
* Role-based access control (RBAC) for the operator.
* A "tailscale" IngressClass.
* ProxyClass, Connector, ProxyGroup, DNSConfig, Recorder, Tailnet custom resource definitions (CRDs).

There are two ways to install the Tailscale Kubernetes Operator:

* Using [Helm][ar-helm].
* Applying [static manifests with kubectl][ar-static-manifests].

## Install using Helm

The Tailscale Kubernetes Operator's Helm charts are available from two chart repositories:

* The https://pkgs.tailscale.com/helmcharts repository contains well-tested charts for [stable Tailscale versions][docs-versions].
* The https://pkgs.tailscale.com/unstable/helmcharts repository contains charts with the very latest changes, published in between official releases.

The charts in both repositories are different versions of the same chart and you can upgrade from one to the other.

> Note:
>
> Helm charts and container images for a new stable Tailscale version are released a few days after the official release.

To install the latest Kubernetes Tailscale operator from https://pkgs.tailscale.com/helmcharts in the tailscale namespace:

1. Add https://pkgs.tailscale.com/helmcharts to your local Helm repositories:

   ```shell
   helm repo add tailscale https://pkgs.tailscale.com/helmcharts
   ```

2. Update your local Helm cache:

   ```shell
   helm repo update
   ```

3. Install the operator, passing in the OAuth client credentials that you created earlier:

   ```shell
   helm upgrade \
     --install \
     tailscale-operator \
     tailscale/tailscale-operator \
     --namespace=tailscale \
     --create-namespace \
     --set-string oauth.clientId="<OAuth client ID>" \
     --set-string oauth.clientSecret="<OAuth client secret>" \
     --wait
   ```

4. [Validate][ar-validation] that the operator has successfully joined your tailnet.
