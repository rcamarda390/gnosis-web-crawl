---
title: "Connect Kubernetes pods to your tailnet using a sidecar: Troubleshooting (cont. 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/connect-kubernetes-pods-to-tailnet-using-sidecar.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect Kubernetes pods to your tailnet using a sidecar: Troubleshooting (cont. 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-kubernetes-pods-to-tailnet-using-sidecar.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-kubernetes-pods-to-tailnet-using-sidecar-6.md
---

# Connect Kubernetes pods to your tailnet using a sidecar

> Source: https://tailscale.com/docs/solutions/connect-kubernetes-pods-to-tailnet-using-sidecar.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect Kubernetes pods to your tailnet using a sidecar: Troubleshooting (cont. 2).

## Troubleshooting (cont. 2)

| Issue                                                          | Impact                                                                                                                                                                                                                                        | Fix                                                                                                                                      |
| -------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Subnet routes overlapping cluster CIDRs                        | If another node advertises your pod or service CIDR as a subnet route, --accept-routes installs those routes through the tun device. In-cluster traffic gets hairpinned through Tailscale, breaking DNS, pod-to-pod, and service discovery. | Before deploying, verify no node in your tailnet advertises routes that overlap with this cluster's pod or service CIDRs.                |
| podManagementPolicy: Parallel at high replica counts         | All pods start simultaneously, flooding the control plane with registrations.                                                                                                                                                                 | Use the default OrderedReady policy or scale incrementally.                                                                            |

## Further exploration

* For workloads where per-pod identity is not required, the [Tailscale Kubernetes Operator][docs-operator] manages shared proxies that serve multiple pods with less operational overhead than running a sidecar in every pod.
* To expose Kubernetes services to your tailnet without per-pod sidecars, configure [cluster ingress][docs-cluster-ingress] through the operator.
* To give cluster workloads outbound access to tailnet resources, configure [cluster egress][docs-cluster-egress] through the operator.
* To restrict which tailnet devices can reach your sidecar pods and on which ports, write [access control policies][docs-access-control] that reference the [ACL tags][docs-tags] you advertise from the sidecar.
* To resolve cluster services while keeping [MagicDNS][docs-magicdns] for tailnet hostnames, configure [split DNS][docs-split-dns] in the admin console.
* To authenticate sidecars without storing long-lived secrets in your cluster, configure [workload identity federation][docs-wif] with a supported identity provider.
* To let a sidecar reach networks that are not directly in the tailnet, advertise [subnet routes][docs-subnet-routers] from the pod.
* For other ways to run Tailscale in containers, refer to the [Tailscale containers overview][docs-containers].

[ar-manifest]: #step-6-deploy-the-sidecar

[ar-rbac]: #step-2-configure-rbac-for-secret-state-storage

[docs-access-control]: /docs/features/access-control

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-cluster-egress]: /docs/kubernetes-operator/egress

[docs-cluster-ingress]: /docs/kubernetes-operator/ingress

[docs-containers]: /docs/features/containers

[docs-dns]: /docs/reference/dns-in-tailscale

[docs-ephemeral-nodes]: /docs/features/ephemeral-nodes

[docs-magicdns]: /docs/features/magicdns

[docs-oauth-clients]: /docs/features/oauth-clients

[docs-operator]: /docs/kubernetes-operator

[docs-quad100]: /docs/reference/quad100

## Further exploration (cont. 1)

[docs-split-dns]: /docs/reference/dns-in-tailscale#restricted-nameservers

[docs-subnet-routers]: /docs/features/subnet-routers

[docs-tags]: /docs/features/tags

[docs-wif]: /docs/features/workload-identity-federation
