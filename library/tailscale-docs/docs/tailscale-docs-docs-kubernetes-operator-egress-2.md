---
title: "Access tailnet resources from your cluster with Egress: Further exploration"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes-operator/egress.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Access tailnet resources from your cluster with Egress: Further exploration."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-egress.md
---

# Access tailnet resources from your cluster with Egress

> Source: https://tailscale.com/docs/kubernetes-operator/egress.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access tailnet resources from your cluster with Egress: Further exploration.

## Further exploration

* [Access a tailnet device][docs-access-device] from your cluster by its MagicDNS name or tailnet IP address.
* [Access an IP address behind a subnet router][docs-access-subnet-ip] from your cluster workloads.
* [Expose Amazon RDS to your tailnet][docs-expose-rds] through an egress proxy.
* [Enable MagicDNS resolution][docs-magicdns-resolution] so workloads can resolve tailnet names in your cluster.
* [Configure high availability][docs-ha] to run multiple egress proxy replicas for production.

[ar-ha-egress]: #high-availability-ha-egress

[ar-further]: #further-exploration

[docs-access-device]: /docs/kubernetes-operator/egress/access-tailnet-service

[docs-access-subnet-ip]: /docs/kubernetes-operator/egress/access-ip-behind-subnet-router

[docs-expose-rds]: /docs/kubernetes-operator/egress/expose-rds-to-tailnet

[docs-ha]: /docs/kubernetes-operator/manage-and-configure/high-availability

[docs-magicdns-resolution]: /docs/kubernetes-operator/egress/enable-magicdns-resolution

[docs-proxygroup]: /docs/kubernetes-operator/concepts/proxygroup
