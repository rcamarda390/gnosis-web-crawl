---
title: "Quickstart tutorial for the Tailscale Kubernetes Operator"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes-operator/quickstart.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Quickstart tutorial for the Tailscale Kubernetes Operator."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-quickstart-2.md
---

# Quickstart tutorial for the Tailscale Kubernetes Operator

> Source: https://tailscale.com/docs/kubernetes-operator/quickstart.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quickstart tutorial for the Tailscale Kubernetes Operator.

Last validated Jul 28, 2026

This topic covers various scenarios that demonstrate the [Tailscale Kubernetes Operator][docs-kubernetes-operator]. You securely expose services, connect multiple clusters, and set up high-availability services, all using Tailscale.

## What the Tailscale Kubernetes Operator does

The Tailscale Kubernetes Operator provides secure connectivity for your Kubernetes clusters. Here are some use cases.

* Secure access: Securely access the [Kubernetes API server][xt-k8s-api-server] over Tailscale, without exposing it to the public internet.
* Expose services: Expose services deployed in your cluster to your tailnet, and optionally to the public internet through [Tailscale Funnel][docs-funnel].
* Connect to other services: Enable pods in your cluster to connect to services in your tailnet, including services in other clusters.
* Subnet routers and exit nodes: The Operator can also act as a [subnet router][docs-subnet-routers] or an [exit node][docs-exit-nodes].

## Prerequisites

Before you begin, make sure you have the following:

* A [Tailscale account](https://login.tailscale.com/start).
* [kubectl][xt-kubectl] installed and configured.
* [helm][xt-helm] installed.
* [kind][xt-kind] installed. This is optional for local clusters.

## Setup

This section covers the initial setup. Start by downloading the getting-started scripts and manifests:

```shell
curl -sL https://tailscale.com/k8s/getting-started.tar.gz | tar xz
cd getting-started
```

This downloads and extracts a getting-started/ directory containing the step scripts and Kubernetes manifests used throughout this topic.

## Enable HTTPS for your tailnet

Refer to [Enabling HTTPS][docs-enabling-https] for instructions.

## Configure Tailscale ACLs

The Operator requires specific [ACLs][docs-acls] to manage devices and services in your tailnet. This is also where you create the tag:k8s-operator that you need in the [next section][ar-create-oauth].

1. Go to the [Access controls](https://console.tailscale.com/admin/acls) in the admin console.
2. Add the following to your ACLs:

   ```json
   {
     "tagOwners": {
       "tag:k8s-operator": ["autogroup:admin"],
       "tag:k8s":          ["tag:k8s-operator"],
     },
     "autoApprovers": {
       "services": {
         "tag:k8s": ["tag:k8s"],
       },
     },
     "acls": [
       // Allow everything to talk to everything in the tailnet. This should
       // be used on personal and test tailnets only.
       {"action": "accept", "src": ["*"], "dst": ["*:*"]},
     ],
     "grants": [
       // Allow everything in the tailnet to talk to the API Server Proxy. This should
       // be used on personal and test tailnets only.
       {
         "src": ["*"],
         "dst": ["tag:k8s-operator"],
         "ip": ["tcp:443"]
       }
     ],
     "nodeAttrs": [
       // Let the Kubernetes operator use Tailscale Funnel
       {
         "target": ["tag:k8s"], // tag that the Tailscale operator uses to tag proxies; defaults to 'tag:k8s'
         "attr":   ["funnel"],
       },
     ],
   }
   ```

   > Note:
   >
   > If you already have a tagOwners, grants, nodeAttrs, autoApprovers or acls section, merge these rules into your existing configuration.
