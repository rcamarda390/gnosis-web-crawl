---
title: "Quickstart tutorial for the Tailscale Kubernetes Operator: High availability (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes-operator/quickstart.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Quickstart tutorial for the Tailscale Kubernetes Operator: High availability (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-quickstart.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-quickstart-5.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-quickstart-7.md
---

# Quickstart tutorial for the Tailscale Kubernetes Operator

> Source: https://tailscale.com/docs/kubernetes-operator/quickstart.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quickstart tutorial for the Tailscale Kubernetes Operator: High availability (cont. 1).

## High availability (cont. 1)

   By applying these manifests to both clusters, you are telling the Tailscale Kubernetes Operator in each cluster to configure the ProxyGroup to advertise the hostname tailnet-connect-game-multi-cluster on the ProxyGroup ingress-proxies. The Kubernetes Service in each cluster is now available at the same MagicDNS name tailnet-connect-game-multi-cluster.<your-tailnet>.

   > Note:
   >
   > The ProxyGroup feature uses [Tailscale Services][docs-tailscale-services]. Refer to the documentation for more information.

2. Access the application using the MagicDNS name http://tailnet-connect-game-multi-cluster.<your-tailnet>. The "Tailnet Connect" game will display with the color of the dots indicating which cluster is serving the request.

3. The same colored dots might display on every refresh, which might not be what you'd expect from regular round-robin load balancing. This is because your Tailscale client tries to find the optimal route to the backend, and it might prefer one destination over the other.

   To simulate a failure and watch the failover in action, scale down the deployment in the cluster whose color you are currently seeing.

   ```shell
   # For cluster-1
   kubectl scale deployment tailnet-connect-game --replicas=0

   # For cluster-2
   kubectl scale deployment tailnet-connect-game --replicas=0
   ```

4. Refresh the page in your browser. After a few seconds, you can observe the game is still running, but now with different colored dots. You are now being served from the other cluster. The ProxyGroup automatically detected the failure and unadvertised itself for this MagicDNS name, causing all traffic to be routed to the healthy replica.

For more information, refer to [Connect services across clusters][docs-connect-services].

## Further exploration

* [Understand the Tailscale Kubernetes Operator][docs-concepts] to learn about its architecture and the custom resources it manages.
* [Manage and configure the Tailscale Kubernetes Operator][docs-manage-and-configure] to operate and tune your deployment.
* [Tailscale Kubernetes Operator reference][docs-reference] for detailed reference documentation.

\[Missing snippet: tailscale\_skill.mdx]

[ar-configure-acls]: #configure-tailscale-acls

[ar-create-oauth]: #create-oauth-credentials-and-configure-secrets

[docs-acls]: /docs/features/access-control#access-control-lists-acls

[docs-api-server-proxy]: /docs/kubernetes-operator/api-server-access/setup-api-over-tailscale

[docs-cni-compatibility]: /docs/kubernetes-operator/reference/compatibility

[docs-concepts]: /docs/kubernetes-operator/concepts

[docs-connect-services]: /docs/kubernetes-operator/ingress/multi-cluster-service-mirroring

[docs-egress]: /docs/kubernetes-operator/egress

[docs-enabling-https]: /docs/how-to/set-up-https-certificates

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-funnel]: /docs/features/tailscale-funnel

[docs-ingress]: /docs/kubernetes-operator/ingress

[docs-k8s-compatibility]: /docs/kubernetes-operator/reference/compatibility#kubernetes-versions

[docs-kubernetes-operator]: /docs/kubernetes-operator

[docs-magicdns]: /docs/features/magicdns

[docs-manage-and-configure]: /docs/kubernetes-operator/manage-and-configure

[docs-multi-cluster]: /docs/kubernetes-operator/ingress/multi-cluster

[docs-oauth-clients]: /docs/features/oauth-clients

[docs-proxygroup]: /docs/kubernetes-operator/concepts/proxygroup

[docs-reference]: /docs/kubernetes-operator/reference

[docs-subnet-routers]: /docs/features/subnet-routers

[docs-tailscale-services]: /docs/features/tailscale-services

[xt-helm]: https://helm.sh/docs/intro/install/

[xt-k8s-annotations]: https://kubernetes.io/docs/concepts/overview/working-with-objects/annotations/
