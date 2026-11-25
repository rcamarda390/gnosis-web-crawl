---
title: "Expose cluster workloads to your tailnet with Ingress: High availability (HA) ingress"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes-operator/ingress.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Expose cluster workloads to your tailnet with Ingress: High availability (HA) ingress."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-ingress.md
---

# Expose cluster workloads to your tailnet with Ingress

> Source: https://tailscale.com/docs/kubernetes-operator/ingress.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Expose cluster workloads to your tailnet with Ingress: High availability (HA) ingress.

## High availability (HA) ingress

A high availability L7 or L3 Ingress is similar to the standalone variant, but uses a [ProxyGroup][docs-proxygroup] to deploy multiple replicas. This lets you:

* Expose a Kubernetes Service or Ingress resource to your tailnet through multiple active ingress proxies, to prevent downtime during proxy Pod restarts.
* Expose many Service and Ingress resources to your tailnet using a smaller number of proxy Pods.

You configure HA by adding a tailscale.com/proxy-group annotation to the Ingress or Service.

On creation of an Ingress or Service, the operator:

* Configures a configuration Secret per replica.
* Configures a ConfigMap with either Tailscale Serve configuration (L7) or iptables/nftables DNAT rules (L3).
* Configures the Ingress ProxyGroup, which forwards traffic, letting devices anywhere in the tailnet access the Service your Ingress points to.
* Creates a [Tailscale Service][docs-tailscale-services] for the Ingress ProxyGroup.

Architecture diagram showing the Tailscale Kubernetes Operator creating a per-replica Secret, a ConfigMap, and a Service for the Ingress ProxyGroup. The Operator configures the Ingress ProxyGroup to forward traffic from a tailnet client to a Kubernetes Service.

To get started with Ingress in HA mode, refer to the L7 or L3 setup guides linked above. Ingress ProxyGroup pods require [additional permissions][docs-permissions].

## TLS certificates and limits

The operator and its proxies provision certificates from Let's Encrypt automatically. Let's Encrypt enforces rate limits on certificate issuance, which can affect busy or frequently redeployed clusters. To understand the limits and configure the operator to work within them, refer to [Let's Encrypt rate limits][docs-lets-encrypt-rate-limits].

## Further exploration

* Expose a Kubernetes workload to the public internet with Tailscale Funnel in [Expose a Kubernetes cluster workload to the public internet using Tailscale Funnel][docs-expose-internet].
* Configure ingress across multiple Kubernetes clusters with [Configure multi-cluster ingress with regional routing][docs-multi-cluster].
* Enable communication between services running in different Kubernetes clusters with [Connect services across clusters][docs-multi-cluster-mirroring].
* Deploy the Tailscale Kubernetes Operator in IPv6 environments with [IPv6 support for the Tailscale Kubernetes Operator][docs-ipv6].

[ar-ha-ingress]: #high-availability-ha-ingress

[ar-layer-3-ingress]: #standalone-layer-3-ingress-for-tcpudp

[ar-layer-7-ingress]: #standalone-layer-7-ingress-for-http-and-https

[ar-tls-certificates]: #tls-certificates-and-limits

[docs-expose-internet]: /docs/kubernetes-operator/ingress/expose-workload-to-internet

[docs-expose-l3]: /docs/kubernetes-operator/ingress/expose-workload-to-tailnet-l3

[docs-expose-l7]: /docs/kubernetes-operator/ingress/expose-workload-to-tailnet-l7

[docs-ipv6]: /docs/kubernetes-operator/reference/ipv6

[docs-lets-encrypt-rate-limits]: /docs/kubernetes-operator/manage-and-configure/lets-encrypt-rate-limits

[docs-multi-cluster]: /docs/kubernetes-operator/ingress/multi-cluster

[docs-multi-cluster-mirroring]: /docs/kubernetes-operator/ingress/multi-cluster-service-mirroring

[docs-permissions]: /docs/kubernetes-operator/reference/rbac

[docs-proxygroup]: /docs/kubernetes-operator/concepts/proxygroup

[docs-serve]: /docs/features/tailscale-serve

[docs-tailscale-services]: /docs/features/tailscale-services
