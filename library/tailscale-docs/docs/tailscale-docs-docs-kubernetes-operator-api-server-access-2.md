---
title: "Access the Kubernetes API server over Tailscale: Limitations"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes-operator/api-server-access.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Access the Kubernetes API server over Tailscale: Limitations."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-api-server-access.md
---

# Access the Kubernetes API server over Tailscale

> Source: https://tailscale.com/docs/kubernetes-operator/api-server-access.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access the Kubernetes API server over Tailscale: Limitations.

## Limitations

The API server proxy has the following limitations:

* In-cluster dependency: The proxy runs inside the cluster. If the cluster cannot schedule pods, you may lose access to the API.
* TLS latency: In-process proxies provision certificates on the first request, which may cause an initial timeout. ProxyGroup deployments avoid this by provisioning certificates before becoming ready.

## Further exploration

* Configure [Kubernetes RBAC][docs-auth-rbac] for the API server proxy.
* Configure [high availability][docs-ha] for the Tailscale Kubernetes Operator.
* Configure [session recording][docs-session-recording] for the API server proxy.

[ar-dedicated]: #dedicated-proxy-proxygroup

[ar-in-process]: #in-process-proxy

[docs-access-api]: /docs/kubernetes-operator/api-server-access/setup-api-over-tailscale

[docs-auth-rbac]: /docs/kubernetes-operator/api-server-access/auth-and-rbac

[docs-grants]: /docs/features/access-control/grants

[docs-ha]: /docs/kubernetes-operator/manage-and-configure/high-availability

[docs-proxygroup]: /docs/kubernetes-operator/concepts/proxygroup

[docs-session-recording]: /docs/kubernetes-operator/recorder

[docs-tags]: /docs/kubernetes-operator/reference/tags

[docs-tailscale-services]: /docs/features/tailscale-services

[xt-k8s-impersonation]: https://kubernetes.io/docs/reference/access-authn-authz/authentication/#user-impersonation
