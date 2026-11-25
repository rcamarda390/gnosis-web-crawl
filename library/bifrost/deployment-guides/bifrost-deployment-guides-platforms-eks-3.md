---
title: "Amazon Elastic Kubernetes Service: Step 4: Verify and access Bifrost"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/platforms/eks.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Amazon Elastic Kubernetes Service: Step 4: Verify and access Bifrost."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-eks.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-eks-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-eks-4.md
---

# Amazon Elastic Kubernetes Service

> Source: https://docs.getbifrost.ai/deployment-guides/platforms/eks.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Elastic Kubernetes Service: Step 4: Verify and access Bifrost.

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
>
> Expected: HTTP 200 and a response containing "status":"ok".

> [tab] With a load balancer
>
> Use this option when the cluster has EKS Auto Mode load balancing or AWS Load Balancer Controller configured:
>
> ```bash theme={null}
> cat >> bifrost-values.yaml <<'EOF'
>
> service:
>   type: LoadBalancer
>   annotations:
>     service.beta.kubernetes.io/aws-load-balancer-type: "external"
>     service.beta.kubernetes.io/aws-load-balancer-nlb-target-type: "ip"
>     service.beta.kubernetes.io/aws-load-balancer-scheme: "internet-facing"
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
> After EXTERNAL-IP displays a hostname, stop the watch and run:
>
> ```bash theme={null}
> export BIFROST_HOST="$(kubectl get service bifrost \
>   --namespace bifrost \
>   -o jsonpath='{.status.loadBalancer.ingress[0].hostname}{.status.loadBalancer.ingress[0].ip}')"
>
> curl --fail --show-error "http://${BIFROST_HOST}/health"
> ```
>
> This creates an HTTP endpoint. Configure TLS through the customer's ingress, gateway, or load-balancer policy before exposing Bifrost to untrusted clients.

## Step 4: Verify and access Bifrost (cont. 1)

> [tab] With ingress
>
> This example uses AWS Load Balancer Controller and an existing ACM certificate. Install the controller using the [AWS Load Balancer Controller guide](https://docs.aws.amazon.com/eks/latest/userguide/lbc-helm.html) before applying these values.
>
> ```bash theme={null}
> cat > ingress-values.yaml <<'EOF'
> service:
>   type: ClusterIP
>
> ingress:
>   enabled: true
>   className: alb
>   annotations:
>     alb.ingress.kubernetes.io/scheme: internet-facing
>     alb.ingress.kubernetes.io/target-type: ip
>     alb.ingress.kubernetes.io/healthcheck-path: /health
>     alb.ingress.kubernetes.io/load-balancer-attributes: idle_timeout.timeout_seconds=3600
>     alb.ingress.kubernetes.io/certificate-arn: "<ACM_CERTIFICATE_ARN>"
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
> Point the hostname to the provisioned load balancer and verify https://<BIFROST_HOSTNAME>/health. Adjust the idle timeout for the longest expected streaming interval.

## Scale Bifrost

### Replica configuration

* Keep OSS with SQLite at one replica.
* Keep OSS with DB-managed configuration at one replica, or use the [file-only OSS multinode pattern](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-multinode.md).
* For Enterprise replicas, use PostgreSQL, enable clustering, enable rbac.podDiscovery, and permit internal cluster ports. Start from [Cluster Mode and HA](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-cluster.md), not from an EKS-specific copy of those values.

An external load balancer distributes client traffic; it does not synchronize Bifrost configuration or governance state.
