---
title: "Docker Deployment: Kubernetes Notes"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/advanced/docker-production.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Docker Deployment: Kubernetes Notes."
relates_to: ["atlassian-mcp-docs-advanced-docker-production"]
---

# Docker Deployment

> Source: https://mcp-atlassian.soomiles.com/docs/advanced/docker-production.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Docker Deployment: Kubernetes Notes.

## Kubernetes Notes

For Kubernetes deployments:

```yaml theme={null}
apiVersion: apps/v1
kind: Deployment
metadata:
  name: mcp-atlassian
spec:
  replicas: 1
  selector:
    matchLabels:
      app: mcp-atlassian
  template:
    metadata:
      labels:
        app: mcp-atlassian
    spec:
      containers:
      - name: mcp-atlassian
        image: ghcr.io/sooperset/mcp-atlassian:latest
        ports:
        - containerPort: 8000
        env:
        - name: TRANSPORT
          value: "sse"
        - name: PORT
          value: "8000"
        envFrom:
        - secretRef:
            name: atlassian-credentials
        livenessProbe:
          httpGet:
            path: /healthz
            port: 8000
          initialDelaySeconds: 10
          periodSeconds: 30
        readinessProbe:
          httpGet:
            path: /healthz
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 10
---
apiVersion: v1
kind: Service
metadata:
  name: mcp-atlassian
spec:
  selector:
    app: mcp-atlassian
  ports:
  - port: 8000
    targetPort: 8000
```

<Tip>
  Use Kubernetes Secrets for credentials. Create with: `kubectl create secret generic atlassian-credentials --from-env-file=.env`
</Tip>

<Tip>
  For high availability, consider running separate deployments for Jira and Confluence services with different `ENABLED_TOOLS` configurations.
</Tip>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
