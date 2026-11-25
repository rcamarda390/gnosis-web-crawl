---
title: "Quickstart tutorial for the Tailscale Kubernetes Operator: Multi-cluster connectivity (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes-operator/quickstart.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Quickstart tutorial for the Tailscale Kubernetes Operator: Multi-cluster connectivity (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-quickstart.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-quickstart-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-quickstart-6.md
---

# Quickstart tutorial for the Tailscale Kubernetes Operator

> Source: https://tailscale.com/docs/kubernetes-operator/quickstart.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quickstart tutorial for the Tailscale Kubernetes Operator: Multi-cluster connectivity (cont. 1).

## Multi-cluster connectivity (cont. 1)

   ```yaml
   # cross-cluster/tailnet-connect-2-egress.yaml (applied to cluster-1)
   apiVersion: v1
   kind: Service
   metadata:
     name: tailnet-connect-2-egress
   spec:
     type: ExternalName
     externalName: placeholder # This will be ignored
   ```

   This Kubernetes Service is of type [ExternalName][xt-k8s-externalname], as the Operator needs this to route traffic to the Tailscale-managed proxy.

   Second, it annotates this service with the MagicDNS name of the service in the other cluster:

   ```shell
   kubectl annotate service tailnet-connect-2-egress \
     tailscale.com/tailnet-fqdn="default-tailnet-connect-2.${magic_dns}"
   ```

   The tailscale.com/tailnet-fqdn annotation tells the Tailscale Kubernetes Operator's egress proxy to resolve requests for tailnet-connect-2-egress.default.svc.cluster.local to the specified MagicDNS name in the tailnet. This lets the application in cluster-1 connect to the application in cluster-2 using a standard Kubernetes service name.

4. Now, if you go back to one of your browser tabs for either cluster (using the MagicDNS names default-tailnet-connect-1.<your-tailnet> or default-tailnet-connect-2.<your-tailnet>), Tailscale logo displays in the UI go from random flashing dots to the dots arranging into a Tailscale logo, and a green "online" indicator below it. The applications are talking to each other across clusters.

For more information, refer to [Access tailnet resources from your cluster with Egress][docs-egress].

## High availability

You can set up a high-availability service with replicas in both clusters. Tailscale's [multi-cluster ingress][docs-multi-cluster] capabilities let you load balance traffic across services in different clusters.

1. Deploy the HA service. To make it easier to distinguish between the clusters, set the CLUSTER_1_COLOR and CLUSTER_2_COLOR environment variables to a color of your choice when running the script. For example:

   ```shell
   CLUSTER_1_COLOR=orange CLUSTER_2_COLOR=purple ./07-tailnet-connect-game-ha.sh
   ```

   This script applies two key manifests to each cluster. First, multi-cluster-replica/proxy-group.yaml defines a [ProxyGroup][docs-proxygroup], which is a custom resource that deploys a group of Tailscale proxies in the Tailscale namespace. This ProxyGroup has a spec.type of ingress, so it is configured to be used for ingress. This spec.type field can also be set to egress or kube-apiserver depending on how you plan to use the ProxyGroup.

   > Note:
   >
   > You can also use spec.replicas to deploy replicas for high availability.

   ```yaml
   # multi-cluster-replica/proxy-group.yaml
   apiVersion: tailscale.com/v1alpha1
   kind: ProxyGroup
   metadata:
     name: ingress-proxies
   spec:
     type: ingress
   ```

   Second, multi-cluster-replica/service.yaml creates a [LoadBalancer][xt-k8s-loadbalancer] service that uses those ProxyGroup proxies (through the tailscale.com/proxy-group annotation) to make the backend accessible to the tailnet.

   ```yaml
   # multi-cluster-replica/service.yaml
   apiVersion: v1
   kind: Service
   metadata:
     name: tailnet-connect-game
     annotations:
       tailscale.com/proxy-group: ingress-proxies # Assigns this service to the ProxyGroup
       tailscale.com/hostname: tailnet-connect-game-multi-cluster # Sets the MagicDNS name for the HA service
   spec:
     type: LoadBalancer
     loadBalancerClass: tailscale # Specifies that Tailscale should manage this LoadBalancer
   ...
   ```
