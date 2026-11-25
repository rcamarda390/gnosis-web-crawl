---
title: "Azure Kubernetes Service: Step 4: Verify and access Bifrost"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/platforms/aks.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Azure Kubernetes Service: Step 4: Verify and access Bifrost."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-aks.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-aks-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-aks-4.md
---

# Azure Kubernetes Service

> Source: https://docs.getbifrost.ai/deployment-guides/platforms/aks.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Azure Kubernetes Service: Step 4: Verify and access Bifrost.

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
> This creates an HTTP endpoint. Configure TLS through the selected Azure or Kubernetes frontend before exposing Bifrost to untrusted clients.
>
> > [!NOTE]
> >
> > AKS-managed Azure Load Balancers use a 30-minute TCP idle timeout by default. For streams that might remain idle longer, configure TCP keepalive or adjust the load balancer idle timeout.

## Step 4: Verify and access Bifrost (cont. 1)

> [tab] With ingress
>
> This example uses the [AKS application-routing add-on](https://learn.microsoft.com/en-us/azure/aks/app-routing). Enable the add-on before applying these values.
>
> ```bash theme={null}
> cat > ingress-values.yaml <<'EOF'
> service:
>   type: ClusterIP
>
> ingress:
>   enabled: true
>   className: webapprouting.kubernetes.azure.com
>   annotations:
>     nginx.ingress.kubernetes.io/proxy-buffering: "off"
>     nginx.ingress.kubernetes.io/proxy-request-buffering: "off"
>     nginx.ingress.kubernetes.io/proxy-read-timeout: "3600"
>     nginx.ingress.kubernetes.io/proxy-send-timeout: "3600"
>   hosts:
>     - host: "<BIFROST_HOSTNAME>"
>       paths:
>         - path: /
>           pathType: Prefix
> EOF
>
> helm upgrade bifrost bifrost/bifrost \
>   --namespace bifrost \
>   --values bifrost-values.yaml \
>   --values ingress-values.yaml \
>   --atomic \
>   --timeout 15m
>
> kubectl get ingress --namespace bifrost --watch
> ```
>
> Point the hostname to the ingress address, configure TLS through the application-routing add-on or another certificate integration, and verify https://<BIFROST_HOSTNAME>/health.

## Scale Bifrost

* OSS with SQLite: one replica.
* OSS with database-managed configuration: one replica, or use [file-only OSS multinode](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-multinode.md).
* Enterprise: PostgreSQL plus [Cluster Mode and HA](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-cluster.md), pod-discovery RBAC, and internal mesh ports.

Azure load balancing distributes requests but does not synchronize Bifrost state.
