---
title: "Connect Kubernetes pods to your tailnet using a sidecar: Restrict inbound traffic"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/connect-kubernetes-pods-to-tailnet-using-sidecar.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect Kubernetes pods to your tailnet using a sidecar: Restrict inbound traffic."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-kubernetes-pods-to-tailnet-using-sidecar.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-kubernetes-pods-to-tailnet-using-sidecar-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-kubernetes-pods-to-tailnet-using-sidecar-5.md
---

# Connect Kubernetes pods to your tailnet using a sidecar

> Source: https://tailscale.com/docs/solutions/connect-kubernetes-pods-to-tailnet-using-sidecar.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect Kubernetes pods to your tailnet using a sidecar: Restrict inbound traffic.

## Restrict inbound traffic

By default, ACL rules in your tailnet policy control which devices can reach the sidecar. Use [ACL tags][docs-tags] and [access control policies][docs-access-control] to restrict inbound traffic to specific sources and ports.

The --shields-up flag rejects all inbound connections at the WireGuard packet filter, regardless of ACLs. Only stateful return traffic for connections the sidecar initiated is allowed through. This makes the pod unreachable from other tailnet devices and defeats one of the main reasons to run a sidecar: bidirectional connectivity. Only use --shields-up if the pod never needs to accept inbound tailnet connections.

## Prevent route conflicts from breaking in-cluster networking

The --accept-routes flag is what gives the sidecar access to [subnet routes][docs-subnet-routers] advertised by other nodes in your tailnet, such as on-prem networks, other clusters, and cloud VPCs. This is core sidecar functionality and is included in the deployment manifest.

However, --accept-routes installs every advertised route into the pod's kernel routing table unconditionally. There is no overlap detection. If any node in your tailnet advertises a subnet route that overlaps with this cluster's pod or service classless inter-domain routing (CIDR) ranges, in-cluster traffic gets routed through the Tailscale tunnel instead of through the container network interface (CNI). This breaks pod-to-pod communication, service discovery, and DNS. Traffic to CoreDNS at the service ClusterIP gets hairpinned through Tailscale and rewritten by network address translation (NAT), and the response cannot route back.

#### How routing works

Tailscale installs accepted routes into a separate Linux routing table (table 52) and uses policy-based routing (ip rule) to direct unmarked packets through that table. Tailscale's own traffic is marked with fwmark 0x80000 to bypass table 52 and use the main routing table instead, preventing loops.

The problem is that IP rules route all unmarked pod traffic through table 52. If table 52 contains a route for your cluster's service CIDR because another node is advertising it, pod traffic to CoreDNS or other services matches that route and gets sent through the Tailscale tun device instead of the CNI.

#### Verify your tailnet before deploying

Before deploying sidecars with --accept-routes, check that no node in your tailnet is advertising your cluster's pod or service CIDRs. You can check advertised routes in the [Machines](https://console.tailscale.com/admin/machines) page of the admin console, or run:

```shell
tailscale status --json | jq '.Peer[] | select(.PrimaryRoutes) | {name: .HostName, routes: .PrimaryRoutes}'
```

## Prevent route conflicts from breaking in-cluster networking (cont. 1)

Compare the output against your cluster's CIDRs:

```shell
kubectl cluster-info dump | grep -m 2 -E "service-cluster-ip-range|cluster-cidr"
```

If there is overlap, either remove the conflicting subnet route from the advertising node or avoid --accept-routes on sidecars in that cluster.

## Step 6: Deploy the sidecar

The following StatefulSet deploys a Tailscale sidecar alongside an nginx container. It uses Kubernetes Secret state storage, kernel networking mode, and metrics.

The initContainer sets IP forwarding sysctls, which requires privileged: true. This is needed when the sidecar uses --accept-routes, advertises subnet routes, or acts as a proxy.

Replace tag:k8s with your ACL tag and update the auth Secret name to match your configuration.
