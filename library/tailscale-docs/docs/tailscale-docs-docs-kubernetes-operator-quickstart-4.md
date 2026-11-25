---
title: "Quickstart tutorial for the Tailscale Kubernetes Operator: Expose a service with Funnel"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes-operator/quickstart.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Quickstart tutorial for the Tailscale Kubernetes Operator: Expose a service with Funnel."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-quickstart.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-quickstart-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-quickstart-5.md
---

# Quickstart tutorial for the Tailscale Kubernetes Operator

> Source: https://tailscale.com/docs/kubernetes-operator/quickstart.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quickstart tutorial for the Tailscale Kubernetes Operator: Expose a service with Funnel.

## Expose a service with Funnel

Now, expose the same service to the public internet using [Tailscale Funnel][docs-funnel].

1. Enable Funnel for the Ingress:

   ```shell
   ./04-tailnet-connect-game-funnel.sh
   ```

   This script applies the ingress/ingress-funnel.yaml manifest, which adds a tailscale.com/funnel: "true" [annotation][xt-k8s-annotations] to the Ingress created in the previous step. This tells the Operator to expose the service publicly through Funnel.

   The resulting Ingress looks like this:

   ```yaml
   # ingress/ingress-funnel.yaml
   apiVersion: networking.k8s.io/v1
   kind: Ingress
   metadata:
     name: tailnet-connect-game
     annotations:
       tailscale.com/funnel: "true"
   spec:
     defaultBackend:
       service:
         name: tailnet-connect-game
         port:
           number: 80
     ingressClassName: tailscale
     tls:
       - hosts:
           - tailnet-connect-game
   ```

2. You can find the public URL in the ADDRESS field of the Ingress using kubectl get ingress tailnet-connect-game.

3. Access the game from your browser using the public URL. You can also try turning Tailscale off on your device to confirm it's accessible from the public internet.

For more information, refer to [Expose cluster workloads to your tailnet with Ingress][docs-ingress].

## Multi-cluster connectivity

This section covers how to connect services running in different clusters. Deploy the demo application to both clusters and configure them to communicate with each other. The demo application has two modes: "game" mode, which you've seen, and "visualizer" mode. In visualizer mode, it attempts to connect to a peer service. You should observe some interesting behavior from it as it tries to connect to the peer service.

1. Deploy the application to both clusters:

   ```shell
   ./05-multi-cluster-deploy.sh
   ```

   This script deploys the application to both clusters. Examine cross-cluster/tailnet-connect-1.yaml:

   ```yaml
   # cross-cluster/tailnet-connect-1.yaml
   apiVersion: v1
   kind: Service
   metadata:
     name: tailnet-connect-1
   spec:
     type: LoadBalancer
     loadBalancerClass: tailscale
   ...
   ---
   apiVersion: apps/v1
   kind: Deployment
   ...
         env:
           - name: PEER_URL
             value: "http://tailnet-connect-2-egress.default.svc.cluster.local"
   ```

   Setting spec.type to LoadBalancer and spec.loadBalancerClass to tailscale tells the Operator to expose this Service to the tailnet with a MagicDNS name. The Deployment is configured to talk to a service named tailnet-connect-2-egress, which you set up next. A similar configuration is applied for cluster-2.

2. Access the web UI. You can access the web UI of the application running in either cluster on the MagicDNS name:

   ```shell
   http://default-tailnet-connect-1.<your-tailnet>
   ```

   or

   ```shell
   http://default-tailnet-connect-2.<your-tailnet>
   ```

   After a few seconds, the web UI indicates that it was unable to connect to the peer service over the tailnet.

3. Configure cross-cluster communication:

   ```shell
   ./06-multi-cluster-connect.sh
   ```

   This script enables pods in one cluster to talk to a service in another cluster. It does this in two steps for each direction. First, it creates a Kubernetes Service:
