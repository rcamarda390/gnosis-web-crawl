---
title: "Use custom domains with Kubernetes Gateway API and Tailscale: Step 2: Configure EnvoyProxy with Tailscale integration"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/kubernetes-operator-byod-gateway-api.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Use custom domains with Kubernetes Gateway API and Tailscale: Step 2: Configure EnvoyProxy with Tailscale integration."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-kubernetes-operator-byod-gateway-api.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-kubernetes-operator-byod-gateway-api-3.md
---

# Use custom domains with Kubernetes Gateway API and Tailscale

> Source: https://tailscale.com/docs/solutions/kubernetes-operator-byod-gateway-api.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use custom domains with Kubernetes Gateway API and Tailscale: Step 2: Configure EnvoyProxy with Tailscale integration.

## Step 2: Configure EnvoyProxy with Tailscale integration

The EnvoyProxy resource configures how Envoy Gateway exposes its service. By specifying Tailscale as the LoadBalancer provider, you enable Envoy to be accessible through your tailnet.

Create an EnvoyProxy resource that configures Envoy to use Tailscale as its LoadBalancer provider:

```yaml
apiVersion: gateway.envoyproxy.io/v1alpha1
kind: EnvoyProxy
metadata:
  name: tailscale-proxy
  namespace: tailscale
spec:
  provider:
    type: Kubernetes
    kubernetes:
      envoyService:
        type: LoadBalancer
        loadBalancerClass: tailscale
        annotations:
          tailscale.com/hostname: gateway-envoy
```

The tailscale.com/hostname annotation assigns a specific Tailscale hostname to the Envoy service (for example, gateway-envoy.example.com.ts.net). The loadBalancerClass: tailscale tells Kubernetes to use the Tailscale Kubernetes Operator for provisioning the LoadBalancer.

## Step 3: Create a GatewayClass

A GatewayClass defines the controller that manages Gateway resources and links them to configuration parameters. This resource connects your Gateway to the EnvoyProxy configuration you created.

Define a GatewayClass that links to your EnvoyProxy configuration:

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: GatewayClass
metadata:
  name: tailscale
spec:
  controllerName: gateway.envoyproxy.io/gatewayclass-controller
  parametersRef:
    group: gateway.envoyproxy.io
    kind: EnvoyProxy
    name: tailscale-proxy
    namespace: tailscale
```

## Step 4: Deploy the Gateway

The Gateway resource defines the network entry point for your custom domain. It specifies which domains to listen for, handles TLS termination, and integrates with cert-manager for automatic certificate provisioning.

Create a Gateway resource that listens for HTTPS traffic on your custom domain:

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: Gateway
metadata:
  name: custom-domain-gateway
  namespace: tailscale
  labels:
    external-dns: enabled
  annotations:
    cert-manager.io/cluster-issuer: letsencrypt-prod
spec:
  gatewayClassName: tailscale
  listeners:
    - name: https
      protocol: HTTPS
      port: 443
      hostname: "app.example.com"
      allowedRoutes:
        namespaces:
          from: All
      tls:
        mode: Terminate
        certificateRefs:
        - group: ''
          kind: Secret
          name: app-example-com-tls
```

Key configuration elements:

* The external-dns: enabled label enables ExternalDNS to discover and process this Gateway.
* The cert-manager.io/cluster-issuer annotation specifies which ClusterIssuer to use for TLS certificates.
* The hostname field defines which domain this listener handles.
* The certificateRefs points to the Secret where cert-manager stores the TLS certificate.

## Step 5: Route traffic to your services

With the Gateway infrastructure in place, create an HTTPRoute to direct traffic to your backend services:

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: app-route
  namespace: default
spec:
  parentRefs:
    - group: gateway.networking.k8s.io
      kind: Gateway
      name: custom-domain-gateway
      namespace: tailscale
  hostnames:
    - "app.example.com"
  rules:
    - matches:
        - path:
            type: PathPrefix
            value: /
      backendRefs:
        - group: ""
          kind: Service
          name: app-service
          port: 80
```

This route configuration:

* Links to your Gateway through parentRefs.
* Specifies which hostname to match.
* Routes all traffic (path /) to your backend service.
