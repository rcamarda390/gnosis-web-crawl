---
title: "Connect Kubernetes pods to your tailnet using a sidecar: Step 6: Deploy the sidecar (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/connect-kubernetes-pods-to-tailnet-using-sidecar.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect Kubernetes pods to your tailnet using a sidecar: Step 6: Deploy the sidecar (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-kubernetes-pods-to-tailnet-using-sidecar.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-kubernetes-pods-to-tailnet-using-sidecar-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-kubernetes-pods-to-tailnet-using-sidecar-6.md
---

# Connect Kubernetes pods to your tailnet using a sidecar

> Source: https://tailscale.com/docs/solutions/connect-kubernetes-pods-to-tailnet-using-sidecar.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect Kubernetes pods to your tailnet using a sidecar: Step 6: Deploy the sidecar (cont. 1).

## Step 6: Deploy the sidecar (cont. 1)

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: tailscale
---
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: tailscale
rules:
  - apiGroups: [""]
    resources: ["secrets"]
    verbs: ["get", "create", "update", "patch"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: tailscale
subjects:
  - kind: ServiceAccount
    name: tailscale
roleRef:
  kind: Role
  name: tailscale
  apiGroup: rbac.authorization.k8s.io
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: my-app
spec:
  replicas: 2
  serviceName: my-app
  selector:
    matchLabels:
      app: my-app
  template:
    metadata:
      labels:
        app: my-app
    spec:
      serviceAccountName: tailscale
      initContainers:
        - name: sysctl
          image: ghcr.io/tailscale/tailscale:latest
          command: ["/bin/sh", "-c"]
          args:
            - |
              sysctl -w net.ipv4.ip_forward=1
              if sysctl net.ipv6.conf.all.forwarding 2>/dev/null; then
                sysctl -w net.ipv6.conf.all.forwarding=1
              fi
          securityContext:
            privileged: true
      containers:
        - name: tailscale
          image: ghcr.io/tailscale/tailscale:latest
          env:
            - name: POD_NAME
              valueFrom:
                fieldRef:
                  fieldPath: metadata.name
            - name: POD_UID
              valueFrom:
                fieldRef:
                  fieldPath: metadata.uid
            - name: TS_KUBE_SECRET
              value: $(POD_NAME)
            - name: TS_CLIENT_ID
              valueFrom:
                secretKeyRef:
                  name: tailscale-oauth
                  key: TS_CLIENT_ID
            - name: TS_CLIENT_SECRET
              valueFrom:
                secretKeyRef:
                  name: tailscale-oauth
                  key: TS_CLIENT_SECRET
            - name: TS_HOSTNAME
              value: $(POD_NAME)
            - name: TS_USERSPACE
              value: "false"
            - name: TS_ACCEPT_DNS
              value: "true"
            - name: TS_EXTRA_ARGS
              value: "--advertise-tags=tag:k8s --accept-routes"
            - name: TS_ENABLE_METRICS
              value: "true"
            - name: TS_LOCAL_ADDR_PORT
              value: "0.0.0.0:9002"
          ports:
            - name: metrics
              containerPort: 9002
              protocol: TCP
          securityContext:
            privileged: true
        - name: app
          image: nginx:latest
          ports:
            - containerPort: 80
```

## Step 7: (Optional) Configure health checks and observability

The Tailscale Kubernetes Operator does not configure startup, liveness, or readiness probes on its proxy containers. It manages container lifecycle internally through the IPN bus. The manifest in this guide follows the same approach.

Setting TS_ENABLE_METRICS=true serves a Prometheus-compatible /metrics endpoint on the address configured by TS_LOCAL_ADDR_PORT (default [::]:9002). Use this for monitoring and alerting.

Setting TS_ENABLE_HEALTH_CHECK=true serves a /healthz endpoint on the same server. The endpoint returns HTTP 200 if the node has at least one tailnet IP address, and 503 otherwise. If you need a health endpoint for external load balancers or service mesh integration, enable this. The manifest above does not enable it by default.

> Warning:
>
> Avoid using /healthz as a Kubernetes livenessProbe. The endpoint returns 503 whenever the node temporarily loses its tailnet IPs, which can happen during transient network disruptions. A liveness probe failure triggers a container restart, which forces a re-registration. This is exactly the pattern that causes cascading failures at scale. Similarly, avoid liveness probes that use MagicDNS resolution (nslookup against 100.100.100.100), as MagicDNS is unavailable during disconnections.
