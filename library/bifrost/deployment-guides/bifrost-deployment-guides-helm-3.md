---
title: "Quick Start: Quick Start (continued 5)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Quick Start: Quick Start (continued 5)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-4.md
---

# Quick Start

> Source: https://docs.getbifrost.ai/deployment-guides/helm.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quick Start: Quick Start (continued 5).

## Quick Start (continued 5)

> [tab] Enterprise
>
> Enterprise customers receive dedicated container images in a private registry, along with additional features, SLAs, and compliance documentation.
>
> > [!NOTE]
> >
> > [Book a demo](https://calendly.com/maximai/bifrost-demo) to know more about our enterprise features.
>
> ## Prerequisites
>
> * Kubernetes cluster (v1.19+)
> * kubectl configured
> * Helm 3.2.0+ installed
> * Enterprise registry credentials (provided by Maxim)
>
> ## Step 1 - Add the Helm Repository
>
> ```bash theme={null}
> helm repo add bifrost https://maximhq.github.io/bifrost/helm-charts
> helm repo update
> ```
>
> ## Step 2 - Create Pull Secret
>
> Create a Kubernetes image pull secret for our private enterprise registry:
>
> > [tab] Google Artifact Registry
> >
> > ```bash theme={null}
> > kubectl create secret docker-registry enterprise-registry-secret \
> >   --docker-server=us-west1-docker.pkg.dev \
> >   --docker-username=_json_key \
> >   --docker-password="$(cat service-account-key.json)" \
> >   --docker-email=your-email@example.com
> > ```
>
> > [tab] AWS ECR
> >
> > ```bash theme={null}
> > kubectl create secret docker-registry enterprise-registry-secret \
> >   --docker-server=123456789.dkr.ecr.us-east-1.amazonaws.com \
> >   --docker-username=AWS \
> >   --docker-password=$(aws ecr get-login-password --region us-east-1)
> > ```
> >
> > > [!NOTE]
> > >
> > > ECR tokens expire after 12 hours. Use the [ECR Credential Helper](https://github.com/awslabs/amazon-ecr-credential-helper) or [ECR Registry Creds operator](https://github.com/upmc-enterprises/registry-creds) for automatic refresh.
>
> > [tab] Azure ACR
> >
> > ```bash theme={null}
> > kubectl create secret docker-registry enterprise-registry-secret \
> >   --docker-server=yourregistry.azurecr.io \
> >   --docker-username=<service-principal-id> \
> >   --docker-password=<service-principal-password>
> > ```
>
> > [tab] Self-Hosted Registry
> >
> > ```bash theme={null}

## Quick Start (continued 6)

> > kubectl create secret docker-registry enterprise-registry-secret \
> >   --docker-server=registry.yourcompany.com \
> >   --docker-username=<username> \
> >   --docker-password=<password>
> > ```
>
> ## Step 3 - Create Required Secrets
>
> ```bash theme={null}
> # Encryption key
> kubectl create secret generic bifrost-encryption \
>   --from-literal=key="$(openssl rand -base64 32)"
>
> # Provider API keys
> kubectl create secret generic provider-keys \
>   --from-literal=openai-api-key='sk-...' \
>   --from-literal=anthropic-api-key='sk-ant-...'
>
> # Admin credentials (for dashboard + governance)
> kubectl create secret generic bifrost-admin-credentials \
>   --from-literal=username='admin' \
>   --from-literal=password='secure-admin-password'
> ```
>
> ## Step 4 - Install
>
> ```yaml theme={null}
> # enterprise.yaml
> image:
>   # Registry URL provided by Maxim
>   repository: us-west1-docker.pkg.dev/bifrost-enterprise/your-org/bifrost
>   tag: "latest"
>
> imagePullSecrets:
>   - name: enterprise-registry-secret
>
> replicaCount: 3
>
> resources:
>   requests:
>     cpu: 1000m
>     memory: 2Gi
>   limits:
>     cpu: 4000m
>     memory: 8Gi
>
> autoscaling:
>   enabled: true
>   minReplicas: 3
>   maxReplicas: 20
>   targetCPUUtilizationPercentage: 70
>   targetMemoryUtilizationPercentage: 80
>
> storage:
>   mode: postgres
>
> postgresql:
>   enabled: true
>   auth:
>     password: "secure-password"   # use existingSecret in production
>   primary:
>     persistence:
>       size: 100Gi
>     resources:
>       requests:
>         cpu: 1000m
>         memory: 2Gi
>       limits:
>         cpu: 4000m
>         memory: 8Gi
>
> vectorStore:
>   enabled: true
>   type: weaviate
>   weaviate:
>     enabled: true
>     persistence:
>       size: 100Gi
>
> ingress:
>   enabled: true
>   className: nginx
>   annotations:
>     cert-manager.io/cluster-issuer: letsencrypt-prod
>     nginx.ingress.kubernetes.io/proxy-body-size: "100m"
>   hosts:
