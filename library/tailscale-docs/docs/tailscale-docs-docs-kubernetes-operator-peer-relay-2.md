---
title: "Host peer relays in Kubernetes with PeerRelay: Customize the LoadBalancer Service"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes-operator/peer-relay.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Host peer relays in Kubernetes with PeerRelay: Customize the LoadBalancer Service."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-peer-relay.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-peer-relay-3.md
---

# Host peer relays in Kubernetes with PeerRelay

> Source: https://tailscale.com/docs/kubernetes-operator/peer-relay.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Host peer relays in Kubernetes with PeerRelay: Customize the LoadBalancer Service.

## Customize the LoadBalancer Service

The operator applies default annotations to every LoadBalancer Service it creates so the Service is provisioned with a public IP address on GCP, AWS, and Azure. If you're targeting a different cloud provider or an in-cluster load balancer controller, use spec.service.annotations to supply the annotations your controller expects. These annotations apply uniformly to every replica.

For example, to steer [MetalLB][xt-metallb] to a specific address pool:

```yaml
apiVersion: tailscale.com/v1alpha1
kind: PeerRelay
metadata:
  name: my-relay
spec:
  replicas: 1
  service:
    annotations:
      metallb.io/address-pool: peer-relays
```

### Change the UDP port

By default, each replica listens on UDP port 41641, and its LoadBalancer Service exposes the same port. To use a different port, such as when a firewall permits only specific ports, set spec.service.port. The replica and its Service always use the same port, because the peer relay advertises its address and port to other tailnet devices and the load balancer must not rewrite the port. This field requires the Tailscale Kubernetes Operator version 1.104 or later.

The following manifest runs a PeerRelay on UDP port 40000:

```yaml
apiVersion: tailscale.com/v1alpha1
kind: PeerRelay
metadata:
  name: my-relay
spec:
  replicas: 1
  service:
    port: 40000
```

Changing the port on an existing PeerRelay briefly interrupts relay traffic while the load balancer updates.

## Deploy on AWS

The AWS Load Balancer Controller provisions a Network Load Balancer (NLB) for each LoadBalancer Service the operator creates. By default the operator does not pin any subnets, so the controller places the load balancer in every availability zone it discovers and gives it an address in each. The operator turns on cross-zone load balancing, which lets any of those addresses reach the replica's pod whichever zone Kubernetes schedules it into. AWS NLBs are exposed as DNS names rather than IP addresses, so the operator resolves the name and advertises the resulting addresses as the replica's endpoint.

This means no AWS-specific configuration is required. Deploy a PeerRelay on EKS the same way you would on any other cluster.
