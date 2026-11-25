---
title: "On-Premise Deployment: Step 3: Create Bifrost Configuration"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/enterprise/on-premise.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use On-Premise Deployment: Step 3: Create Bifrost Configuration."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-on-premise.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-on-premise-3.md
---

# On-Premise Deployment

> Source: https://docs.getbifrost.ai/deployment-guides/enterprise/on-premise.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use On-Premise Deployment: Step 3: Create Bifrost Configuration.

## Step 3: Create Bifrost Configuration

> [!NOTE]
>
> If you use PostgreSQL for config_store or logs_store, ensure the target database is UTF8 encoded. See [PostgreSQL UTF8 Requirement](https://docs.getbifrost.ai/quickstart/gateway/setting-up.md#postgresql-utf8-requirement).

```yaml theme={null}
apiVersion: v1
kind: Secret
metadata:
  name: bifrost-config
  namespace: bifrost
type: Opaque
stringData:
  config.json: |
    {
      "config_store": {
        "enabled": true,
        "type": "postgres",
        "config": {
          "host": "postgres.bifrost.svc.cluster.local",
          "port": "5432",
          "user": "bifrost",
          "password": "YOUR_PASSWORD",
          "db_name": "bifrost",
          "ssl_mode": "disable"
        }
      },
      "logs_store": {
        "enabled": true,
        "type": "postgres",
        "config": {
          "host": "postgres.bifrost.svc.cluster.local",
          "port": "5432",
          "user": "bifrost",
          "password": "YOUR_PASSWORD",
          "db_name": "bifrost",
          "ssl_mode": "disable"
        }
      }
    }
```

## Step 4: Deploy Bifrost

```yaml theme={null}
apiVersion: apps/v1
kind: Deployment
metadata:
  name: bifrost
  namespace: bifrost
spec:
  replicas: 2
  selector:
    matchLabels:
      app: bifrost
  template:
    metadata:
      labels:
        app: bifrost
    spec:
      imagePullSecrets:
      - name: bifrost-pull-secret
      containers:
      - name: bifrost
        image: REGION-docker.pkg.dev/BIFROST_PROJECT/YOUR_HUB_SLUG/bifrost:latest
        ports:
        - containerPort: 8080
          name: http
        resources:
          requests:
            cpu: "250m"
            memory: "512Mi"
          limits:
            cpu: "1000m"
            memory: "2Gi"
        livenessProbe:
          httpGet:
            path: /health
            port: 8080
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 8080
          initialDelaySeconds: 10
          periodSeconds: 5
        volumeMounts:
        - name: config
          mountPath: /app/data/config.json
          subPath: config.json
        - name: data
          mountPath: /app/data
      volumes:
      - name: config
        secret:
          secretName: bifrost-config
      - name: data
        persistentVolumeClaim:
          claimName: bifrost-data
---
apiVersion: v1
kind: Service
metadata:
  name: bifrost
  namespace: bifrost
spec:
  selector:
    app: bifrost
  ports:
  - port: 80
    targetPort: 8080
    protocol: TCP
  type: ClusterIP
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: bifrost-data
  namespace: bifrost
spec:
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
```

## Step 5: Expose Bifrost (Optional)

> [tab] Ingress
>
> ```yaml theme={null}
> apiVersion: networking.k8s.io/v1
> kind: Ingress
> metadata:
>   name: bifrost
>   namespace: bifrost
>   annotations:
>     nginx.ingress.kubernetes.io/proxy-body-size: "50m"
> spec:
>   ingressClassName: nginx
>   rules:
>   - host: bifrost.your-domain.com
>     http:
>       paths:
>       - path: /
>         pathType: Prefix
>         backend:
>           service:
>             name: bifrost
>             port:
>               number: 80
>   tls:
>   - hosts:
>     - bifrost.your-domain.com
>     secretName: bifrost-tls
> ```

> [tab] LoadBalancer
>
> ```yaml theme={null}
> apiVersion: v1
> kind: Service
> metadata:
>   name: bifrost-lb
>   namespace: bifrost
> spec:
>   selector:
>     app: bifrost
>   ports:
>   - port: 80
>     targetPort: 8080
>     protocol: TCP
>   type: LoadBalancer
> ```

> [tab] NodePort
>
> ```yaml theme={null}
> apiVersion: v1
> kind: Service
> metadata:
>   name: bifrost-nodeport
>   namespace: bifrost
> spec:
>   selector:
>     app: bifrost
>   ports:
>   - port: 80
>     targetPort: 8080
>     nodePort: 30080
>     protocol: TCP
>   type: NodePort
> ```
