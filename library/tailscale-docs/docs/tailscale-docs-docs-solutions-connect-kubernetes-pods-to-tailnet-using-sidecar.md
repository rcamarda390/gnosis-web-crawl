---
title: "Connect Kubernetes pods to your tailnet using a sidecar"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/connect-kubernetes-pods-to-tailnet-using-sidecar.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect Kubernetes pods to your tailnet using a sidecar."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-kubernetes-pods-to-tailnet-using-sidecar-2.md
---

# Connect Kubernetes pods to your tailnet using a sidecar

> Source: https://tailscale.com/docs/solutions/connect-kubernetes-pods-to-tailnet-using-sidecar.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect Kubernetes pods to your tailnet using a sidecar.

Last validated Mar 28, 2026

Some Kubernetes workloads need their own identity on a network outside the cluster, where each pod is individually addressable, named, and governed by its own access rules. Standard Kubernetes networking gives pods ephemeral IPs behind service abstractions, so reaching specific pods from elsewhere usually means standing up VPN gateways, firewall rules, or ingress controllers that do not preserve per-pod identity. A Tailscale sidecar solves this by running the Tailscale client as a secondary container inside your pod. Containers in a pod share a network namespace and lifecycle, so the sidecar extends your application with tailnet connectivity without modifying the application itself, and the pod picks up a dedicated identity on your Tailscale network, known as a tailnet.

Use a sidecar when you need per-pod identity in the tailnet. Each replica becomes its own device, so you can write [access control rules][docs-access-control] that target specific pods, give individual workloads stable tailnet hostnames, or grant a pod outbound access to tailnet resources without exposing the rest of the cluster. Stateful workloads, jump hosts, and dedicated proxies are common cases. The trade-off is operational: at 1,000 pods you have 1,000 tailscaled instances, 1,000 device registrations, and 1,000 keepalive connections to manage. If your workloads only need shared connectivity into or out of the cluster, the [Tailscale Kubernetes Operator][docs-operator] runs shared proxies that handle [ingress][docs-cluster-ingress], [egress][docs-cluster-egress], lifecycle, state, and authentication for you.

This guide covers how to run the Tailscale container image as a sidecar in Kubernetes without the operator. It addresses state persistence, DNS, authentication, routing, and common failure modes. By the end, you'll have a production-ready sidecar deployment with stable identity, correct DNS resolution, and the security hardening needed to run at scale.

## Prerequisites

Before you begin, make sure you have the following:

* A Kubernetes cluster with role-based access control (RBAC) enabled.
* A Tailscale account with [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) permissions.
* An [OAuth client][docs-oauth-clients] or [auth key][docs-auth-keys] configured with appropriate [access control list (ACL) tags][docs-tags].
* A ServiceAccount with permissions to read and write Secrets in the sidecar's namespace (for Kubernetes Secret state storage).

## Step 1: Persist state to avoid re-registrations

State management is the most critical configuration decision for a Tailscale sidecar. When the Tailscale container starts, it generates a node key and registers with the control plane. If that key is not persisted, every container restart generates a new key and registers a new device. At scale, this can create a surge of registrations that overwhelms the control plane and triggers rate limits.

> Warning:
>
> Never use --state=mem: or leave state unconfigured in production. Each restart registers a new device and, under load, the resulting flood of registrations can cause sustained outages that do not self-heal.

## (Recommended) Use a Kubernetes Secret

Store state in a Kubernetes Secret using TS_KUBE_SECRET. When set, containerboot automatically passes --state=kube:<secret_name> to tailscaled, so you do not need to set a separate state flag. This is the most durable option because state survives both container restarts and pod restarts. Use a StatefulSet so each replica gets a stable pod name for its Secret.

```yaml
env:
  - name: TS_KUBE_SECRET
    value: $(POD_NAME)
```

When running in Kubernetes, TS_KUBE_SECRET defaults to tailscale. Set it explicitly to use per-replica Secrets with a StatefulSet, or set it to "" to disable Kubernetes Secret storage entirely.

This requires the sidecar's ServiceAccount to have get, create, update, and patch permissions on Secrets. Refer to the [RBAC section][ar-rbac] below for the full Role definition.
