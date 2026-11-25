---
title: "Google Kubernetes Engine: Step 4: Verify and access Bifrost"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/platforms/gke.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Google Kubernetes Engine: Step 4: Verify and access Bifrost."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-gke.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-gke-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-gke-4.md
---

# Google Kubernetes Engine

> Source: https://docs.getbifrost.ai/deployment-guides/platforms/gke.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Google Kubernetes Engine: Step 4: Verify and access Bifrost.

## Step 4: Verify and access Bifrost

```bash theme={null}
kubectl wait --namespace bifrost \
  --for=condition=Ready pod \
  --selector=app.kubernetes.io/name=bifrost \
  --timeout=10m

kubectl get pods,service --namespace bifrost
```

Choose how you want to access the deployment:

> [tab] Without a load balancer
>
> ```bash theme={null}
> kubectl port-forward service/bifrost --namespace bifrost 8080:8080
> ```
>
> Keep that terminal open. In another terminal:
>
> ```bash theme={null}
> curl --fail --show-error http://127.0.0.1:8080/health
> ```

> [tab] With a load balancer
>
> ```bash theme={null}
> cat >> bifrost-values.yaml <<'EOF'
>
> service:
>   type: LoadBalancer
> EOF
>
> helm upgrade bifrost bifrost/bifrost \
>   --namespace bifrost \
>   --values bifrost-values.yaml \
>   --atomic \
>   --timeout 15m
>
> kubectl get service bifrost --namespace bifrost --watch
> ```
>
> After EXTERNAL-IP displays an address, stop the watch and run:
>
> ```bash theme={null}
> export BIFROST_HOST="$(kubectl get service bifrost \
>   --namespace bifrost \
>   -o jsonpath='{.status.loadBalancer.ingress[0].hostname}{.status.loadBalancer.ingress[0].ip}')"
>
> curl --fail --show-error "http://${BIFROST_HOST}:8080/health"
> ```
>
> This creates an HTTP endpoint. Configure TLS through the selected Google Cloud or Kubernetes frontend before exposing Bifrost to untrusted clients.

## Step 4: Verify and access Bifrost (cont. 1)

> [tab] With ingress
>
> This example uses [GKE Ingress](https://cloud.google.com/kubernetes-engine/docs/how-to/ingress-configuration). It configures the Bifrost health path explicitly through a BackendConfig.
>
> ```bash theme={null}
> cat > gke-ingress.yaml <<'EOF'
> apiVersion: cloud.google.com/v1
> kind: BackendConfig
> metadata:
>   name: bifrost-backend
>   namespace: bifrost
> spec:
>   timeoutSec: 3600
>   healthCheck:
>     type: HTTP
>     requestPath: /health
>     port: 8080
> ---
> apiVersion: networking.k8s.io/v1
> kind: Ingress
> metadata:
>   name: bifrost
>   namespace: bifrost
>   annotations:
>     kubernetes.io/ingress.class: gce
> spec:
>   rules:
>     - host: "<BIFROST_HOSTNAME>"
>       http:
>         paths:
>           - path: /
>             pathType: Prefix
>             backend:
>               service:
>                 name: bifrost
>                 port:
>                   number: 8080
> EOF
>
> kubectl annotate service bifrost \
>   --namespace bifrost \
>   'cloud.google.com/neg={"ingress":true}' \
>   'cloud.google.com/backend-config={"default":"bifrost-backend"}' \
>   --overwrite
>
> kubectl apply -f gke-ingress.yaml
> kubectl get ingress --namespace bifrost --watch
> ```
>
> Point the hostname to the ingress address, configure a Google-managed certificate or another TLS implementation, and verify https://<BIFROST_HOSTNAME>/health.

## Scale Bifrost

* OSS with SQLite: one replica.
* OSS DB-managed configuration: one replica; alternatively use [file-only OSS multinode](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-multinode.md).
* Enterprise: PostgreSQL plus [Cluster Mode and HA](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-cluster.md), pod-discovery RBAC, and internal mesh reachability.

GKE load balancing and NEGs distribute traffic; they do not provide Bifrost state synchronization.
