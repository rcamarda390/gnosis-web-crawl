---
title: "Tailscale on Kubernetes: Userspace sidecar"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale on Kubernetes: Userspace sidecar."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-3.md
---

# Tailscale on Kubernetes

> Source: https://tailscale.com/docs/kubernetes.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale on Kubernetes: Userspace sidecar.

## Userspace sidecar

You can also run the sidecar in [userspace networking mode][docs-userspace-networking]. Userspace networking reduces the permissions Tailscale needs to run. The downside is that outbound connectivity from the pod to the tailnet requires either the [SOCKS5 proxy or HTTP proxy][docs-userspace-networking-socks5-vs-http].

1. Create and login to the sample nginx pod with a Tailscale sidecar:

   ```shell
   make userspace-sidecar | kubectl apply -f-
   # If not using an auth key, authenticate by grabbing the Login URL here:
   kubectl logs nginx ts-sidecar
   ```

2. Check if you can connect to nginx over Tailscale:

   ```shell
   curl http://nginx
   ```

   Or, if you have [MagicDNS][docs-magicdns] disabled:

   ```shell
   curl "http://$(tailscale ip -4 nginx)"
   ```

## Sample proxy

Running a Tailscale proxy lets you provide inbound connectivity to a Kubernetes Service.

> Note:
>
> Visit the [Kubernetes operator ingress][docs-kubernetes-operator-ingress] page for details on deploying an ingress proxy using the operator instead.

1. Provide the ClusterIP of the service you want to reach by either:

   Creating a new deployment

   ```shell
   kubectl create deployment nginx --image nginx
   kubectl expose deployment nginx --port 80
   export TS_DEST_IP="$(kubectl get svc nginx -o=jsonpath='{.spec.clusterIP}')"
   ```

   Using an existing service

   ```shell
   export TS_DEST_IP="$(kubectl get svc <SVC_NAME> -o=jsonpath='{.spec.clusterIP}')"
   ```

2. Deploy the proxy pod:

   ```shell
   make proxy | kubectl apply -f-
   # If not using an auth key, authenticate by grabbing the Login URL here:
   kubectl logs proxy
   ```

3. Check if you can connect to nginx over Tailscale:

   ```shell
   curl http://proxy
   ```

   Or, if you have [MagicDNS][docs-magicdns] disabled:

   ```shell
   curl "http://$(tailscale ip -4 proxy)"
   ```

## Subnet router

Running a Tailscale [subnet router][docs-subnets] lets you access the entire Kubernetes cluster network (assuming NetworkPolicies allow) over Tailscale.

> Note:
>
> Visit the [Kubernetes operator subnet routers][docs-kubernetes-operator-connector] page for details on deploying a subnet router using the operator instead.

1. Identify the Pod/Service CIDRs that cover your Kubernetes cluster. These will vary depending on [which CNI][xt-kubernetes-cluster-networking] you are using and on the Cloud Provider you are using. Add these to the TS_ROUTES variable as comma-separated values.

   ```shell
   SERVICE_CIDR=10.20.0.0/16
   POD_CIDR=10.42.0.0/15
   export TS_ROUTES=$SERVICE_CIDR,$POD_CIDR
   ```

2. Deploy the subnet-router pod.

   ```shell
   make subnet-router | kubectl apply -f-
   # If not using an auth key, authenticate by grabbing the Login URL here:
   kubectl logs subnet-router
   ```

3. In the [Machines](https://console.tailscale.com/admin/machines) page of the admin console, ensure that the routes for the subnet-router are enabled.

4. Make sure that any client you want to connect from has --accept-routes enabled.

5. Check if you can connect to a ClusterIP or a PodIP over Tailscale:

   ```shell
   # Get the Service IP
   INTERNAL_IP="$(kubectl get svc <SVC_NAME> -o=jsonpath='{.spec.clusterIP}')"
   # or, the Pod IP
   # INTERNAL_IP="$(kubectl get po <POD_NAME> -o=jsonpath='{.status.podIP}')"
   INTERNAL_PORT=8080
   curl http://$INTERNAL_IP:$INTERNAL_PORT
   ```

## (Optional) Add DNS information

By default, we do not set DNS for containers. To enable [MagicDNS][docs-magicdns] for a Kubernetes container, you will need to export TS_ACCEPT_DNS=true in the environment.
