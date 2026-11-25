---
title: "Connect Kubernetes pods to your tailnet using a sidecar: Step 4: Handle DNS in the pod"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/connect-kubernetes-pods-to-tailnet-using-sidecar.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect Kubernetes pods to your tailnet using a sidecar: Step 4: Handle DNS in the pod."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-kubernetes-pods-to-tailnet-using-sidecar.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-kubernetes-pods-to-tailnet-using-sidecar-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-kubernetes-pods-to-tailnet-using-sidecar-4.md
---

# Connect Kubernetes pods to your tailnet using a sidecar

> Source: https://tailscale.com/docs/solutions/connect-kubernetes-pods-to-tailnet-using-sidecar.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect Kubernetes pods to your tailnet using a sidecar: Step 4: Handle DNS in the pod.

## Step 4: Handle DNS in the pod

When TS_ACCEPT_DNS is set to true, tailscaled completely replaces /etc/resolv.conf with nameserver 100.100.100.100 (the [Quad100][docs-quad100] [MagicDNS][docs-magicdns] resolver). Because all containers in a pod share /etc/resolv.conf, this affects DNS for the application container too, not just the sidecar.

This creates two problems:

* During startup, before Tailscale connects, 100.100.100.100 is not reachable. DNS queries from any container in the pod fail until the sidecar is fully connected.
* After startup, cluster-internal DNS names (like kubernetes.default.svc) are resolved through [MagicDNS][docs-magicdns] instead of CoreDNS. Whether these queries succeed depends upon your tailnet's [DNS configuration][docs-dns]. If your tailnet has upstream resolvers configured or [split DNS][docs-split-dns] routes that cover the query, it works. If not, cluster service lookups break.

## (Optional) Accept DNS using split DNS

Most sidecars need [MagicDNS][docs-magicdns] to resolve tailnet hostnames. Set TS_ACCEPT_DNS=true and add a [split DNS][docs-split-dns] route so that cluster service lookups still reach CoreDNS.

In the [DNS](https://console.tailscale.com/admin/dns) page of the admin console, add a split DNS entry:

* Domain: svc.cluster.local
* Nameserver: Your cluster's CoreDNS ClusterIP (for example, 10.96.0.10)

You can find your cluster's CoreDNS IP with:

```shell
kubectl get svc -n kube-system kube-dns -o jsonpath='{.spec.clusterIP}'
```

With this configuration, when tailscaled replaces /etc/resolv.conf with 100.100.100.100, queries for *.svc.cluster.local are forwarded from MagicDNS to your cluster's CoreDNS through the split DNS route. All other queries use your tailnet's DNS resolvers or MagicDNS as normal.

> Note:
>
> This approach works when all your sidecars run in a single cluster. If you run sidecars across multiple clusters, each cluster has a different CoreDNS ClusterIP, and a single split DNS entry for svc.cluster.local can only point to one of them. For multi-cluster environments, assign each cluster a unique DNS domain (for example, cluster-a.k8s) and configure per-cluster split DNS routes that resolve to each cluster's CoreDNS. Alternatively, configure [global nameservers][docs-dns] in your tailnet so that queries without a matching split DNS route fall back to a resolver that can handle them.

> Warning:
>
> With TS_ACCEPT_DNS=true, DNS in the pod is unavailable during the startup window before Tailscale connects. If the application container starts before the sidecar is ready, its DNS queries fail. Configure the application container to tolerate transient DNS failures, or use Kubernetes native sidecar containers so the Tailscale container can start before the application container.

## (Optional) Disable DNS takeover

If the sidecar does not need [MagicDNS][docs-magicdns] resolution and only needs to reach tailnet devices by IP, set TS_ACCEPT_DNS=false to prevent tailscaled from modifying /etc/resolv.conf. Cluster DNS works normally with no additional configuration.

```yaml
- name: TS_ACCEPT_DNS
  value: "false"
```

## Step 5: Harden the sidecar

Running a sidecar in every pod expands the surface area for misconfiguration. The following sections cover the security context the Tailscale container needs, how to use tags to scope access, and the routing and shields behavior to be aware of before exposing your pods to the tailnet.

## Security context

The deployment manifest uses privileged: true on both the initContainer and the Tailscale container. This matches the [operator's proxy template][docs-operator], which also runs the Tailscale container as privileged. Kernel networking mode needs to create tun devices, configure iptables/nftables rules, and modify routing tables, all of which require elevated privileges.

## Tag-based access control

Use --advertise-tags to assign [ACL tags][docs-tags] to sidecar nodes. Tags let you write access control rules for your Kubernetes workloads without managing individual device identities:

```yaml
- name: TS_EXTRA_ARGS
  value: "--advertise-tags=tag:k8s"
```
