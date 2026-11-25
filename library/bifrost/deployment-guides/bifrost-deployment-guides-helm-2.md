---
title: "Quick Start: Quick Start (continued 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Quick Start: Quick Start (continued 2)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-3.md
---

# Quick Start

> Source: https://docs.getbifrost.ai/deployment-guides/helm.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quick Start: Quick Start (continued 2).

## Quick Start (continued 2)

> >   --set bifrost.encryptionKeySecret.name="bifrost-encryption-key" \
> >   --set bifrost.encryptionKeySecret.key="encryption-key" \
> >   --set 'bifrost.providers.openai.keys[0].name=primary' \
> >   --set 'bifrost.providers.openai.keys[0].value=env.OPENAI_API_KEY' \
> >   --set 'bifrost.providers.openai.keys[0].weight=1' \
> >   --set bifrost.providerSecrets.openai.existingSecret="provider-keys" \
> >   --set bifrost.providerSecrets.openai.key="openai-api-key" \
> >   --set bifrost.providerSecrets.openai.envVar="OPENAI_API_KEY"
> > ```
>
> > [tab] Production (PostgreSQL + HA)
> >
> > High-availability setup - 3 replicas, PostgreSQL, autoscaling, ingress.
> >
> > ```bash theme={null}
> > # 1. Create secrets
> > kubectl create secret generic bifrost-encryption-key \
> >   --from-literal=encryption-key="$(openssl rand -base64 32)"
> >
> > kubectl create secret generic postgres-credentials \
> >   --from-literal=password="$(openssl rand -base64 32)"
> >
> > kubectl create secret generic provider-keys \
> >   --from-literal=openai-api-key='sk-...'
> > ```
> >
> > ```yaml theme={null}
> > # production.yaml
> > image:
> >   tag: "v1.4.11"
> >
> > replicaCount: 3
> >
> > storage:
> >   mode: postgres
> >
> > postgresql:
> >   enabled: true
> >   auth:
> >     username: bifrost
> >     database: bifrost
> >     existingSecret: "postgres-credentials"
> >     secretKeys:
> >       adminPasswordKey: "password"
> >   primary:
> >     persistence:
> >       size: 50Gi
> >     resources:
> >       requests:
> >         cpu: 500m
> >         memory: 1Gi
> >       limits:
> >         cpu: 2000m
> >         memory: 2Gi
> >
> > autoscaling:
> >   enabled: true
> >   minReplicas: 3
> >   maxReplicas: 10
> >   targetCPUUtilizationPercentage: 70
> >   targetMemoryUtilizationPercentage: 80
> >
> > ingress:
> >   enabled: true
> >   className: nginx
> >   annotations:
> >     cert-manager.io/cluster-issuer: letsencrypt-prod
> >   hosts:
> >     - host: bifrost.yourdomain.com

## Quick Start (continued 3)

> >       paths:
> >         - path: /
> >           pathType: Prefix
> >   tls:
> >     - secretName: bifrost-tls
> >       hosts:
> >         - bifrost.yourdomain.com
> >
> > resources:
> >   requests:
> >     cpu: 500m
> >     memory: 1Gi
> >   limits:
> >     cpu: 2000m
> >     memory: 2Gi
> >
> > bifrost:
> >   encryptionKeySecret:
> >     name: "bifrost-encryption-key"
> >     key: "encryption-key"
> >
> >   client:
> >     initialPoolSize: 500
> >     dropExcessRequests: true
> >     enableLogging: true
> >
> >   providers:
> >     openai:
> >       keys:
> >         - name: "openai-primary"
> >           value: "env.OPENAI_API_KEY"
> >           weight: 1
> >
> >   providerSecrets:
> >     openai:
> >       existingSecret: "provider-keys"
> >       key: "openai-api-key"
> >       envVar: "OPENAI_API_KEY"
> >
> >   plugins:
> >     telemetry:
> >       enabled: true
> >       version: 1
> >     logging:
> >       enabled: true
> >       version: 1
> >     governance:
> >       enabled: true
> >       version: 1
> > ```
> >
> > ```bash theme={null}
> > # 2. Install
> > helm install bifrost bifrost/bifrost -f production.yaml
> > ```
>
> > [!NOTE]
> >
> > image.tag is required - the chart will not start without it. Check [Docker Hub](https://hub.docker.com/r/maximhq/bifrost/tags) for available versions.
>
> ## Step 3 - Verify
>
> ```bash theme={null}
> # Check pods are running
> kubectl get pods -l app.kubernetes.io/name=bifrost
>
> # Port forward and hit the health endpoint
> kubectl port-forward svc/bifrost 8080:8080
> curl http://localhost:8080/health
>
> # Check Prometheus metrics
> curl http://localhost:8080/metrics
> ```
>
> ## Step 4 - Configure Providers & Plugins
>
> ```bash theme={null}
> # Make your first inference call
> curl http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Hello from Bifrost!"}]
>   }'
> ```
>

## Quick Start (continued 4)

> Next steps: jump to Next Steps.
