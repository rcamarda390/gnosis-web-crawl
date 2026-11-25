---
title: "Host peer relays in Kubernetes with PeerRelay: Pin replicas to Elastic IPs"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes-operator/peer-relay.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Host peer relays in Kubernetes with PeerRelay: Pin replicas to Elastic IPs."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-peer-relay.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-peer-relay-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-peer-relay-4.md
---

# Host peer relays in Kubernetes with PeerRelay

> Source: https://tailscale.com/docs/kubernetes-operator/peer-relay.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Host peer relays in Kubernetes with PeerRelay: Pin replicas to Elastic IPs.

## Pin replicas to Elastic IPs

Use spec.aws.elasticIPs when the peer relay must be reachable on addresses you control, such as when the addresses are referenced by a firewall rule elsewhere. Each entry pairs an Elastic IP (EIP) allocation ID with the subnet its load balancer is provisioned in, and replica N uses entry N.

Pinning a subnet enables only that subnet's availability zone on the replica's load balancer, and a Network Load Balancer only forwards to targets in a zone enabled on it. Otherwise, nothing else constrains where Kubernetes schedules the replica's pod, so you must also keep the pods in that zone with a [ProxyClass][docs-operator-proxyclass].

1. Allocate one EIP per intended replica.

2. Create a ProxyClass that pins pods to the zone where your subnets are located:

   ```yaml
   apiVersion: tailscale.com/v1alpha1
   kind: ProxyClass
   metadata:
     name: relay-zone
   spec:
     statefulSet:
       pod:
         nodeSelector:
           topology.kubernetes.io/zone: us-east-1a
   ```

3. Create the PeerRelay resource referencing that ProxyClass, with a paired list of allocations and subnets. The list must be at least as long as spec.replicas, and every subnet must be a public subnet in the zone the ProxyClass pins:

   ```yaml
   apiVersion: tailscale.com/v1alpha1
   kind: PeerRelay
   metadata:
     name: my-relay
   spec:
     replicas: 3
     proxyClass: relay-zone
     aws:
       elasticIPs:
         - allocationID: eipalloc-0aaaaaaaaaaaaaaaa
           subnetID: subnet-0aaaaaaaaaaaaaaaa
         - allocationID: eipalloc-0bbbbbbbbbbbbbbbb
           subnetID: subnet-0bbbbbbbbbbbbbbbb
         - allocationID: eipalloc-0cccccccccccccccc
           subnetID: subnet-0cccccccccccccccc
   ```

Each replica has its own load balancer, so several replicas can name subnets in the same zone, each with its own Elastic IP. A standard VPC Elastic IP is regional rather than zonal, so it takes the zone of whichever subnet you pair it with.

## Pin replicas to Elastic IPs (cont. 1)

> Warning:
>
> Every replica of a PeerRelay shares one pod template, so a ProxyClass can hold the pods in a single zone but cannot place different replicas in different zones. Therefore, pinning Elastic IPs confines the whole PeerRelay to one availability zone, which gives up the zone redundancy that running several replicas otherwise provides. Omit spec.aws if you want replicas spread across zones.

> Note:
>
> spec.aws.elasticIPs overrides any service.beta.kubernetes.io/aws-load-balancer-eip-allocations or service.beta.kubernetes.io/aws-load-balancer-subnets annotations supplied via spec.service.annotations. If both are set the per-replica values in spec.aws.elasticIPs take precedence.

## Customization

You can customize the resources the operator creates for a PeerRelay with a [ProxyClass][docs-operator-proxyclass]. Reference the ProxyClass by name using spec.proxyClass:

```yaml
apiVersion: tailscale.com/v1alpha1
kind: PeerRelay
metadata:
  name: my-relay
spec:
  replicas: 3
  proxyClass: my-proxy-class
```

You can find the full list of configuration options in the [PeerRelay API reference][xt-gh-tailscale-k8s-peerrelay].

## Static endpoints

Peer relays advertise one or more [static endpoints][docs-peer-relay-static-endpoints] so that other tailnet devices can reach them at a stable ip:port even when the device is behind a load balancer or NAT. Outside Kubernetes you configure static endpoints yourself with tailscale set --relay-server-static-endpoints.

The PeerRelay CRD handles this for you: for each replica, the operator reads the public address the cloud has assigned to the replica's LoadBalancer Service and writes it into the replica's tailscaled configuration as the static endpoint. You don't need to run tailscale set on the pods and you don't need to know the public IPs in advance.

Use the CLI approach for peer relays running on standalone devices where you manage the network configuration yourself. Use the PeerRelay CRD for peer relays running inside a Kubernetes cluster.
