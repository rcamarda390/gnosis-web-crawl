---
title: "Quick Start: Quick Start (continued 6)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Quick Start: Quick Start (continued 6)."
relates_to: ["bifrost-deployment-guides-helm", "bifrost-deployment-guides-helm-3", "bifrost-deployment-guides-helm-5"]
---

# Quick Start

> Source: https://docs.getbifrost.ai/deployment-guides/helm.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Quick Start: Quick Start (continued 6).

## Quick Start (continued 6)

    ```yaml theme={null}
    # enterprise.yaml
    image:
      # Registry URL provided by Maxim
      repository: us-west1-docker.pkg.dev/bifrost-enterprise/your-org/bifrost
      tag: "latest"

    imagePullSecrets:
      - name: enterprise-registry-secret

    replicaCount: 3

    resources:
      requests:
        cpu: 1000m
        memory: 2Gi
      limits:
        cpu: 4000m
        memory: 8Gi

    autoscaling:
      enabled: true
      minReplicas: 3
      maxReplicas: 20
      targetCPUUtilizationPercentage: 70
      targetMemoryUtilizationPercentage: 80

    storage:
      mode: postgres

    postgresql:
      enabled: true
      auth:
        password: "secure-password"   # use existingSecret in production
      primary:
        persistence:
          size: 100Gi
        resources:
          requests:
            cpu: 1000m
            memory: 2Gi
          limits:
            cpu: 4000m
            memory: 8Gi

    vectorStore:
      enabled: true
      type: weaviate
      weaviate:
        enabled: true
        persistence:
          size: 100Gi

    ingress:
      enabled: true
      className: nginx
      annotations:
        cert-manager.io/cluster-issuer: letsencrypt-prod
        nginx.ingress.kubernetes.io/proxy-body-size: "100m"
      hosts:
        - host: bifrost.yourcompany.com
          paths:
            - path: /
              pathType: Prefix
      tls:
        - secretName: bifrost-tls
          hosts:
            - bifrost.yourcompany.com

    bifrost:
      encryptionKeySecret:
        name: "bifrost-encryption"
        key: "key"

      client:
        initialPoolSize: 1000
        dropExcessRequests: true
        enableLogging: true
        disableContentLogging: false    # set true for HIPAA/compliance
        logRetentionDays: 365
        enforceGovernanceHeader: true
        maxRequestBodySizeMb: 100
        allowedOrigins:
          - "https://yourcompany.com"
          - "https://*.yourcompany.com"

      providers:
        openai:
          keys:
            - name: "openai-primary"
              value: "env.OPENAI_API_KEY"
              weight: 1
        anthropic:
          keys:
            - name: "anthropic-primary"
              value: "env.ANTHROPIC_API_KEY"
              weight: 1

      providerSecrets:
        openai:
          existingSecret: "provider-keys"
          key: "openai-api-key"
          envVar: "OPENAI_API_KEY"
        anthropic:
          existingSecret: "provider-keys"
          key: "anthropic-api-key"
          envVar: "ANTHROPIC_API_KEY"

      governance:
        authConfig:
          isEnabled: true
          disableAuthOnInference: false
          existingSecret: "bifrost-admin-credentials"
          usernameKey: "username"
          passwordKey: "password"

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
          config:
            is_vk_mandatory: true
        semanticCache:
          enabled: true
          version: 1
          config:
            provider: "openai"
            embedding_model: "text-embedding-3-small"
            dimension: 1536
            threshold: 0.85
            ttl: "1h"

    affinity:
      podAntiAffinity:
        requiredDuringSchedulingIgnoredDuringExecution:
          - labelSelector:
              matchLabels:
                app.kubernetes.io/name: bifrost
            topologyKey: kubernetes.io/hostname
    ```

## Quick Start (continued 7)

    ```bash theme={null}
    helm install bifrost bifrost/bifrost -f enterprise.yaml
    ```

    Next steps: jump to [Next Steps](#next-steps).

    ## Enterprise Support

    Enterprise customers have access to:

    * Dedicated Slack channel for support
    * Priority bug fixes and feature requests
    * Custom feature development
    * SLA guarantees
    * Compliance documentation (SOC2, HIPAA, etc.)

    Contact [support@getmaxim.ai](mailto:support@getmaxim.ai) for support.
  </Tab>
</Tabs>

***
