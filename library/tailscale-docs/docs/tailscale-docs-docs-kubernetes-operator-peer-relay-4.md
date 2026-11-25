---
title: "Host peer relays in Kubernetes with PeerRelay: Add static endpoints"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes-operator/peer-relay.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Host peer relays in Kubernetes with PeerRelay: Add static endpoints."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-peer-relay.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-peer-relay-3.md
---

# Host peer relays in Kubernetes with PeerRelay

> Source: https://tailscale.com/docs/kubernetes-operator/peer-relay.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Host peer relays in Kubernetes with PeerRelay: Add static endpoints.

## Add static endpoints

Tailnet devices might not be able to reach a replica at the address its load balancer reports. For example, a NAT device or firewall might sit in front of the cluster, or no load balancer controller might assign the LoadBalancer Service an address. In these cases, list the addresses that tailnet devices can reach in spec.staticEndpoints. This field requires the Tailscale Kubernetes Operator version 1.104 or later.

Each entry is an ip:port pair. Enclose IPv6 addresses in brackets, and quote those entries in YAML:

```yaml
apiVersion: tailscale.com/v1alpha1
kind: PeerRelay
metadata:
  name: my-relay
spec:
  replicas: 1
  staticEndpoints:
    - 203.0.113.10:41641
    - "[2001:db8::10]:41641"
```

The operator advertises these endpoints for every replica, alongside the addresses it discovers from each replica's load balancer, and lists them in status.endpoints. If an entry uses an address that a replica's load balancer already provides, the entry's port replaces the port the load balancer provides for that address. Each address can appear only once across all entries.

A replica with only static endpoints still becomes ready. This lets you run a PeerRelay in a cluster where no load balancer controller assigns addresses to LoadBalancer Services.

## Verify the peer relay

To verify that peer relay traffic is flowing, generate traffic between two tailnet devices that can't reach each other directly and run tailscale status. When a device uses a peer relay, its connection type is reported as peer-relay:

```shell
tailscale status | grep peer-relay
```

You can also list the peer relays the local device knows about:

```shell
tailscale debug peer-relay-servers
```

Refer to the [peer relay documentation][docs-peer-relay] for more detail on how peer relay connections are established and verified.

## Troubleshooting

If you encounter issues, refer to [Troubleshooting the Tailscale Kubernetes Operator][docs-operator-troubleshooting].

[ar-configure-a-grant-policy]: #configure-a-grant-policy

[ar-pin-replicas-to-elastic-ips]: #pin-replicas-to-elastic-ips

[docs-acls-autoapprovers]: /docs/reference/syntax/policy-file#auto-approvers

[docs-acls-tag-owners]: /docs/reference/syntax/policy-file#tag-owners

[docs-grant-app-capabilities]: /docs/features/access-control/grants/grants-app-capabilities

[docs-grants]: /docs/features/access-control/grants

[docs-operator-proxyclass]: /docs/kubernetes-operator/concepts/proxyclass

[docs-operator-setup]: /docs/kubernetes-operator/install-operator

[docs-operator-troubleshooting]: /docs/kubernetes-operator/reference/troubleshooting

[docs-peer-relay]: /docs/features/peer-relay

[docs-peer-relay-static-endpoints]: /docs/features/peer-relay#static-endpoints

[docs-tags]: /docs/features/tags

[xt-aws-lb-controller]: https://kubernetes-sigs.github.io/aws-load-balancer-controller

[xt-gh-tailscale-k8s-peerrelay]: https://github.com/tailscale/tailscale/blob/main/k8s-operator/api.md

[xt-k8s-custom-resources]: https://kubernetes.io/docs/concepts/extend-kubernetes/api-extension/custom-resources

[xt-metallb]: https://metallb.io/
