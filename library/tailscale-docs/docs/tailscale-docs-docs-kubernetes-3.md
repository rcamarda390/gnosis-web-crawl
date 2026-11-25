---
title: "Tailscale on Kubernetes: Remove ephemeral nodes from a tailnet"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale on Kubernetes: Remove ephemeral nodes from a tailnet."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-2.md
---

# Tailscale on Kubernetes

> Source: https://tailscale.com/docs/kubernetes.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale on Kubernetes: Remove ephemeral nodes from a tailnet.

## Remove ephemeral nodes from a tailnet

When an ephemeral node goes offline, it is automatically removed from your tailnet. You can also control ephemeral node removal using the [tailscale logout][docs-cli-logout] command to either manually force the removal or incorporate the command into the [tailscaled][docs-tailscaled] Tailscale daemon. For more information, refer to [Ephemeral nodes][docs-ephemeral-nodes-faq].

[ar-use-the-kubernetes-operator]: #use-the-kubernetes-operator

[docs-access-control]: /docs/features/access-control

[docs-auth-keys-types]: /docs/features/access-control/auth-keys#types-of-auth-keys

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-cli-logout]: /docs/reference/tailscale-cli#logout

[docs-docker]: /docs/features/containers/docker

[docs-ephemeral-nodes-faq]: /docs/features/ephemeral-nodes#faq

[docs-ephemeral-nodes]: /docs/features/ephemeral-nodes

[docs-kubernetes-operator]: /docs/kubernetes-operator

[docs-kubernetes-operator-ingress]: /docs/kubernetes-operator/ingress

[docs-kubernetes-operator-connector]: /docs/kubernetes-operator/connector

[docs-magicdns]: /docs/features/magicdns

[docs-sidecar-production]: /docs/solutions/connect-kubernetes-pods-to-tailnet-using-sidecar

[docs-subnets]: /docs/features/subnet-routers

[docs-tailscaled]: /docs/reference/tailscaled

[docs-userspace-networking-socks5-vs-http]: /docs/concepts/userspace-networking#socks5-vs-http

[docs-userspace-networking]: /docs/concepts/userspace-networking

[xt-kubernetes-api-kube-apiserver]: https://kubernetes.io/docs/concepts/architecture/#kube-apiserver

[xt-kubernetes-cluster-networking]: https://kubernetes.io/docs/concepts/cluster-administration/networking

[xt-kubernetes-secret]: https://kubernetes.io/docs/concepts/configuration/secret

[xt-kubernetes-service-dns-name]: https://kubernetes.io/docs/concepts/services-networking/service
