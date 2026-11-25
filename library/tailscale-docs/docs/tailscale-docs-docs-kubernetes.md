---
title: "Tailscale on Kubernetes"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale on Kubernetes."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-2.md
---

# Tailscale on Kubernetes

> Source: https://tailscale.com/docs/kubernetes.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale on Kubernetes.

Last validated May 29, 2026

Kubernetes is a popular method for deploying, scaling, and managing containerized applications. There are many ways you can use Tailscale with Kubernetes. Examples include for ingress to Kubernetes services, egress to a tailnet, and secure access to the cluster control plane (kube-apiserver). You can run Tailscale inside a Kubernetes Cluster using the [Tailscale Kubernetes Operator][ar-use-the-kubernetes-operator], or as a sidecar, as a proxy, or as a subnet router. This doc shows several common ways.

Tailscale is available as a [Docker image][docs-docker].

## Prerequisites

You can follow the examples in this doc by cloning from GitHub. For example:

```shell
gh repo clone tailscale/tailscale
cd tailscale/docs/k8s
```

## Setup

1. (Optional) You can choose to use an [auth key][docs-auth-keys] to automate your container logging in
   to your tailnet. Create an auth key in the [Keys](https://console.tailscale.com/admin/settings/keys) page of the admin console.
   We recommend using an [ephemeral key][docs-ephemeral-nodes] for this purpose, since it will
   automatically clean up devices after they shut down. We also recommend using a
   [reusable key][docs-auth-keys-types] so when containers are stopped and started they can still connect to
   your tailnet.

Tailscale's auth key generation page

   > Note:

   If you don't provide the key, you can still authenticate by logging in at the URL provided in logs when using the container image below.

   ```yaml
   apiVersion: v1
   kind: Secret
   metadata:
     name: tailscale-auth
   stringData:
     TS_AUTHKEY: tskey-0123456789abcdef
   ```

2. Tailscale (v1.16 or later) supports storing state inside a
   [Kubernetes Secret][xt-kubernetes-secret].

   Configure role-based access control (RBAC) to allow the Tailscale pod to read/write the tailscale secret.

   ```shell
   export SA_NAME=tailscale
   export TS_KUBE_SECRET=tailscale-auth
   make rbac | kubectl apply -f-
   ```

## Use the Kubernetes operator

Tailscale also provides the [Tailscale Kubernetes Operator][docs-kubernetes-operator]. The Kubernetes operator lets you:

* Expose [services][xt-kubernetes-service-dns-name] in your Kubernetes cluster to your Tailscale network (known as a tailnet).
* Securely connect to the [Kubernetes control plane (kube-apiserver)][xt-kubernetes-api-kube-apiserver] by using an API server proxy, with or without authentication.
* Egress from a Kubernetes cluster to an external service in your tailnet.

## Sample sidecar

Running as a sidecar lets you directly expose a Kubernetes pod over Tailscale. This is particularly useful if you do not wish to expose a service on the public internet. This method enables bi-directional connectivity between the pod and other devices in the tailnet. You can use [access control policies][docs-access-control] to control traffic flow.

> Note:
>
> The examples below are intended for quick testing. For deployments with persistent state and DNS configuration, refer to the [sidecar deployment guide][docs-sidecar-production].

1. Create and login to the sample nginx pod with a Tailscale sidecar:

   ```shell
   make sidecar | kubectl apply -f-
   # If not using an auth key, authenticate by grabbing the Login URL here:
   kubectl logs nginx ts-sidecar
   ```

2. Check if you can connect to nginx over Tailscale:

   ```shell
   curl http://nginx
   ```

   Or, if you have [MagicDNS][docs-magicdns] disabled:

   ```shell
   curl "http://$(tailscale ip -4 nginx)"
   ```
