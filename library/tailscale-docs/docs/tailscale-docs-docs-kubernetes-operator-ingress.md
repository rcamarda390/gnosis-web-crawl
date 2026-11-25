---
title: "Expose cluster workloads to your tailnet with Ingress"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes-operator/ingress.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Expose cluster workloads to your tailnet with Ingress."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-ingress-2.md
---

# Expose cluster workloads to your tailnet with Ingress

> Source: https://tailscale.com/docs/kubernetes-operator/ingress.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Expose cluster workloads to your tailnet with Ingress.

Last validated Jun 5, 2026

Cluster ingress lets you expose cluster workloads to your tailnet, making them accessible to other devices on your Tailscale network. The operator deploys ingress proxy Pods that forward traffic to backend Services.

You can expose Kubernetes Services to your tailnet at two different layers:

* [Layer 7 (HTTP/HTTPS)][ar-layer-7-ingress] for exposing web applications and APIs.
* [Layer 3 (TCP/UDP)][ar-layer-3-ingress] for exposing services like databases or message queues.

At either layer, you can run ingress in standalone mode using a single proxy pod, or in [high availability][ar-ha-ingress] mode using a [ProxyGroup][docs-proxygroup] with multiple replicas. Tailscale recommends high availability mode for production use cases.

This page explains the ingress architecture for both layers, proxy modes, and TLS certificate provisioning.

> Note:
>
> Ingress does not expose services to the public internet by default. For more information, refer to [Expose a Kubernetes cluster workload to the public internet using Tailscale Funnel][docs-expose-internet].

## Standalone layer 7 ingress for HTTP and HTTPS

Layer 7 Ingress lets you expose web applications and APIs.

You configure this with an Ingress object with ingressClassName: tailscale. The proxy uses [Tailscale Serve][docs-serve] to accept traffic.

On creation of an Ingress, the operator:

* Creates a (combined) configuration and state Secret.
* Creates an ingress proxy Pod (single replica StatefulSet) that forwards traffic, letting devices anywhere in the tailnet access the Ingress.
* Automatically provisions a secure MagicDNS name with a [valid TLS certificate for each Ingress][ar-tls-certificates].

Architecture diagram showing the Tailscale Kubernetes Operator creating a Secret and StatefulSet for a Layer 7 ingress proxy. The proxy pod forwards traffic from a tailnet client to a Kubernetes Service.

L7 Ingress can also be used with [High availability][ar-ha-ingress] configuration.

For more information about exposing a layer 7 workload, refer to [Expose a cluster workload to your tailnet at layer 7][docs-expose-l7].

## Standalone layer 3 ingress for TCP/UDP

You can use Layer 3 ingress to expose services like databases or message queues.

You configure this with a Service object that selects the application's pods, using either:

* The annotation tailscale.com/expose: "true".
* .spec.type set to LoadBalancer and .spec.loadBalancerClass set to tailscale.

The operator creates:

* A combined configuration and state Secret.
* An ingress proxy Pod using a single replica StatefulSet that forwards traffic, letting devices anywhere in the tailnet access the Service.

This Pod uses iptables or nftables rules to DNAT traffic bound for the proxy's tailnet IP address to the Service's internal cluster IP address instead.

Architecture diagram showing the Tailscale Kubernetes Operator creating a Secret and StatefulSet for a Layer 3 ingress proxy. The proxy pod forwards traffic from a tailnet client to a Kubernetes Service.

You can use L3 Ingress with [high availability][ar-ha-ingress] configuration, and on new or existing Services.

For more information about exposing a layer 3 workload, refer to [Expose a cluster workload to your tailnet at layer 3][docs-expose-l3].
