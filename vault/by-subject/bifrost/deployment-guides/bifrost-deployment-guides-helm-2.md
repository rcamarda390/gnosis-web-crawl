---
title: "Quick Start: Quick Start (continued 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Quick Start: Quick Start (continued 2)."
relates_to: ["bifrost-deployment-guides-helm", "bifrost-deployment-guides-helm-3"]
---

# Quick Start

> Source: https://docs.getbifrost.ai/deployment-guides/helm.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Quick Start: Quick Start (continued 2).

## Quick Start (continued 2)

        ```yaml theme={null}
        # production.yaml
        image:
          tag: "v1.4.11"

        replicaCount: 3

        storage:
          mode: postgres

        postgresql:
          enabled: true
          auth:
            username: bifrost
            database: bifrost
            existingSecret: "postgres-credentials"
            secretKeys:
              adminPasswordKey: "password"
          primary:
            persistence:
              size: 50Gi
            resources:
              requests:
                cpu: 500m
                memory: 1Gi
              limits:
                cpu: 2000m
                memory: 2Gi

        autoscaling:
          enabled: true
          minReplicas: 3
          maxReplicas: 10
          targetCPUUtilizationPercentage: 70
          targetMemoryUtilizationPercentage: 80

        ingress:
          enabled: true
          className: nginx
          annotations:
            cert-manager.io/cluster-issuer: letsencrypt-prod
          hosts:
            - host: bifrost.yourdomain.com
              paths:
                - path: /
                  pathType: Prefix
          tls:
            - secretName: bifrost-tls
              hosts:
                - bifrost.yourdomain.com

        resources:
          requests:
            cpu: 500m
            memory: 1Gi
          limits:
            cpu: 2000m
            memory: 2Gi

        bifrost:
          encryptionKeySecret:
            name: "bifrost-encryption-key"
            key: "encryption-key"

          client:
            initialPoolSize: 500
            dropExcessRequests: true
            enableLogging: true

          providers:
            openai:
              keys:
                - name: "openai-primary"
                  value: "env.OPENAI_API_KEY"
                  weight: 1

          providerSecrets:
            openai:
              existingSecret: "provider-keys"
              key: "openai-api-key"
              envVar: "OPENAI_API_KEY"

          plugins:
            telemetry:
              enabled: true
              version: 1
            logging:
              enabled: true
              version: 1
            governance:
              enabled: true
              version: 1
        ```

## Quick Start (continued 3)

        ```bash theme={null}
        # 2. Install
        helm install bifrost bifrost/bifrost -f production.yaml
        ```
      </Tab>
    </Tabs>

    <Note>
      `image.tag` is required - the chart will not start without it. Check [Docker Hub](https://hub.docker.com/r/maximhq/bifrost/tags) for available versions.
    </Note>

    ## Step 3 - Verify

    ```bash theme={null}
    # Check pods are running
    kubectl get pods -l app.kubernetes.io/name=bifrost

    # Port forward and hit the health endpoint
    kubectl port-forward svc/bifrost 8080:8080
    curl http://localhost:8080/health

    # Check Prometheus metrics
    curl http://localhost:8080/metrics
    ```

    ## Step 4 - Configure Providers & Plugins

    ```bash theme={null}
    # Make your first inference call
    curl http://localhost:8080/v1/chat/completions \
      -H "Content-Type: application/json" \
      -d '{
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": "Hello from Bifrost!"}]
      }'
    ```

    Next steps: jump to [Next Steps](#next-steps).
  </Tab>

  <Tab title="Enterprise">
    Enterprise customers receive dedicated container images in a private registry, along with additional features, SLAs, and compliance documentation.

    <Note>
      [Book a demo](https://calendly.com/maximai/bifrost-demo) to know more about our enterprise features.
    </Note>

    ## Prerequisites

    * Kubernetes cluster (v1.19+)
    * `kubectl` configured
    * Helm 3.2.0+ installed
    * Enterprise registry credentials (provided by Maxim)

    ## Step 1 - Add the Helm Repository

    ```bash theme={null}
    helm repo add bifrost https://maximhq.github.io/bifrost/helm-charts
    helm repo update
    ```

    ## Step 2 - Create Pull Secret

    Create a Kubernetes image pull secret for our private enterprise registry:
