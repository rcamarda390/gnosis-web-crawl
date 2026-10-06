---
title: "Cluster Mode & HA: Peer Discovery (cont. 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/cluster.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Cluster Mode & HA: Peer Discovery (cont. 2)."
relates_to: ["bifrost-deployment-guides-helm-cluster", "bifrost-deployment-guides-helm-cluster-2", "bifrost-deployment-guides-helm-cluster-4"]
---

# Cluster Mode & HA

> Source: https://docs.getbifrost.ai/deployment-guides/helm/cluster.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Cluster Mode & HA: Peer Discovery (cont. 2).

## Peer Discovery (cont. 2)

    ```bash theme={null}
    helm install bifrost bifrost/bifrost -f cluster-consul-discovery-values.yaml
    ```
  </Tab>

  <Tab title="etcd">
    ```yaml theme={null}
    bifrost:
      cluster:
        enabled: true
        discovery:
          enabled: true
          type: etcd
          serviceName: "bifrost-cluster"
          etcdEndpoints:
            - "http://etcd-0.etcd.default.svc.cluster.local:2379"
            - "http://etcd-1.etcd.default.svc.cluster.local:2379"
            - "http://etcd-2.etcd.default.svc.cluster.local:2379"
        gossip:
          port: 7946
    ```
  </Tab>

  <Tab title="mDNS">
    Best for local development or bare-metal clusters where multicast is available.

    ```yaml theme={null}
    bifrost:
      cluster:
        enabled: true
        discovery:
          enabled: true
          type: mdns
          mdnsService: "_bifrost._tcp"
        gossip:
          port: 7946
    ```
  </Tab>
</Tabs>

***

## Allowed Address Space

Restrict gossip to a specific subnet (useful in multi-tenant clusters):

```yaml theme={null}
bifrost:
  cluster:
    discovery:
      enabled: true
      type: kubernetes
      k8sNamespace: "default"
      k8sLabelSelector: "app.kubernetes.io/name=bifrost"
      allowedAddressSpace:
        - "10.0.0.0/8"
        - "172.16.0.0/12"
```

***

## Region-Aware Routing

Tag replicas with a region identifier for latency-aware routing:

```yaml theme={null}
bifrost:
  cluster:
    enabled: true
    region: "us-east-1"
```

***

## Full HA Production Example

```yaml theme={null}
# ha-production-values.yaml
image:
  tag: "v1.4.11"

replicaCount: 3

resources:
  requests:
    cpu: 1000m
    memory: 1Gi
  limits:
    cpu: 4000m
    memory: 4Gi

autoscaling:
  enabled: true
  minReplicas: 3
  maxReplicas: 15
  targetCPUUtilizationPercentage: 70
  targetMemoryUtilizationPercentage: 75
  behavior:
    scaleDown:
      stabilizationWindowSeconds: 300
      policies:
        - type: Pods
          value: 1
          periodSeconds: 120
    scaleUp:
      stabilizationWindowSeconds: 30

terminationGracePeriodSeconds: 90
lifecycle:
  preStop:
    exec:
      command: ["sh", "-c", "sleep 20"]

ingress:
  enabled: true
  className: nginx
  annotations:
    cert-manager.io/cluster-issuer: letsencrypt-prod
    nginx.ingress.kubernetes.io/proxy-body-size: "100m"
    nginx.ingress.kubernetes.io/proxy-read-timeout: "300"
  hosts:
    - host: bifrost.yourdomain.com
      paths:
        - path: /
          pathType: Prefix
  tls:
    - secretName: bifrost-tls
      hosts:
        - bifrost.yourdomain.com

storage:
  mode: postgres

postgresql:
  external:
    enabled: true
    host: "rds.us-east-1.amazonaws.com"
    port: 5432
    user: bifrost
    database: bifrost
    sslMode: require
    existingSecret: "postgres-credentials"
    passwordKey: "password"

bifrost:
  encryptionKeySecret:
    name: "bifrost-encryption"
    key: "encryption-key"

  client:
    initialPoolSize: 1000
    dropExcessRequests: true
    enableLogging: true
    enforceGovernanceHeader: true

  cluster:
    enabled: true
    region: "us-east-1"
    discovery:
      enabled: true
      type: kubernetes
      k8sNamespace: "default"
      k8sLabelSelector: "app.kubernetes.io/name=bifrost"
    gossip:
      port: 7946
      config:
        timeoutSeconds: 10
        successThreshold: 3
        failureThreshold: 3

  plugins:
    telemetry:
      enabled: true
      config:
        push_gateway:
          enabled: true
          push_gateway_url: "http://prometheus-pushgateway.monitoring.svc.cluster.local:9091"
          push_interval: 15
    logging:
      enabled: true
    governance:
      enabled: true
      config:
        is_vk_mandatory: true

affinity:
  podAntiAffinity:
    requiredDuringSchedulingIgnoredDuringExecution:
      - labelSelector:
          matchLabels:
            app.kubernetes.io/name: bifrost
        topologyKey: kubernetes.io/hostname

serviceAccount:
  create: true
  annotations: {}
```
