---
title: "Use custom domains with Kubernetes Gateway API and Tailscale: Conclusion"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/kubernetes-operator-byod-gateway-api.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Use custom domains with Kubernetes Gateway API and Tailscale: Conclusion."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-kubernetes-operator-byod-gateway-api.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-kubernetes-operator-byod-gateway-api-4.md
---

# Use custom domains with Kubernetes Gateway API and Tailscale

> Source: https://tailscale.com/docs/solutions/kubernetes-operator-byod-gateway-api.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use custom domains with Kubernetes Gateway API and Tailscale: Conclusion.

## Conclusion

You've successfully configured custom domains for services exposed through Tailscale using the Kubernetes Gateway API. This setup provides:

* Automated DNS management: ExternalDNS automatically creates and updates DNS records based on your Gateway configurations
* Automatic TLS certificates: cert-manager provisions and renews certificates without manual intervention
* Flexible routing: Gateway API enables sophisticated traffic routing rules
* Secure access: All traffic remains within your tailnet, maintaining Tailscale's security model

This architecture scales well as you add more services, requiring only new HTTPRoute resources to expose additional applications. The combination of Tailscale's secure networking with Kubernetes Gateway API's routing capabilities provides a robust platform for internal service exposure.

For more advanced configurations, explore [Gateway API traffic policies][xt-gateway-api-policies] or [customize the Tailscale Kubernetes Operator][docs-operator-customization] for your specific requirements.

[xt-k8s-gateway-api]: https://kubernetes.io/docs/concepts/services-networking/gateway/

[xt-tls-termination]: https://en.wikipedia.org/wiki/TLS_termination_proxy

[xt-envoy-gateway]: https://gateway.envoyproxy.io/

[xt-external-dns]: https://github.com/kubernetes-sigs/external-dns

[xt-cert-manager]: https://cert-manager.io/docs/

[xt-coredns]: https://coredns.io/

[xt-bind]: https://en.wikipedia.org/wiki/BIND

[xt-pihole]: https://github.com/MoJo2600/pihole-kubernetes

[xt-gateway-api-policies]: https://gateway-api.sigs.k8s.io/guides/

[co-security]: /security

[docs-operator-install]: /docs/kubernetes-operator

[docs-operator-oauth]: /docs/kubernetes-operator/install-operator

[docs-subnets]: /docs/features/subnet-routers

[docs-split-dns]: /docs/reference/dns-in-tailscale#restricted-nameservers

[docs-operator-customization]: /docs/kubernetes-operator/reference/tags

## Conclusion (cont. 1)

[docs-operator-byod-gateway-api-troubleshooting]: /docs/reference/troubleshooting/containers/kubernetes-operator/byod-gateway-api
