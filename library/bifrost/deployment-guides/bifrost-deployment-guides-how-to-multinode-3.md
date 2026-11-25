---
title: "Multinode Deployment: Docker Compose"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/how-to/multinode.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Multinode Deployment: Docker Compose."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-multinode.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-multinode-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-multinode-4.md
---

# Multinode Deployment

> Source: https://docs.getbifrost.ai/deployment-guides/how-to/multinode.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Multinode Deployment: Docker Compose.

## Docker Compose

Share the configuration using a bind mount:

```yaml theme={null}
version: '3.8'

services:
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
    depends_on:
      - bifrost-1
      - bifrost-2
      - bifrost-3

  bifrost-1:
    image: maximhq/bifrost:latest
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
    volumes:
      - ./config.json:/app/config.json:ro
    expose:
      - "8080"

  bifrost-2:
    image: maximhq/bifrost:latest
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
    volumes:
      - ./config.json:/app/config.json:ro
    expose:
      - "8080"

  bifrost-3:
    image: maximhq/bifrost:latest
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
    volumes:
      - ./config.json:/app/config.json:ro
    expose:
      - "8080"
```

nginx.conf for load balancing:

```nginx theme={null}
events {
    worker_connections 1024;
}

http {
    upstream bifrost {
        least_conn;
        server bifrost-1:8080;
        server bifrost-2:8080;
        server bifrost-3:8080;
    }

    server {
        listen 80;

        location / {
            proxy_pass http://bifrost;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_connect_timeout 60s;
            proxy_send_timeout 60s;
            proxy_read_timeout 60s;
        }

        location /health {
            access_log off;
            return 200 "healthy\n";
        }
    }
}
```

## Bare Metal / VM Deployment

For bare metal or VM deployments, distribute the configuration file using:

* NFS mount - Mount a shared NFS directory containing config.json
* rsync - Sync the config file from a central location to all nodes
* Configuration management - Use Ansible, Chef, or Puppet to deploy identical configs

Example with rsync:

```bash theme={null}
# On config server - push to all nodes
for node in node1 node2 node3; do
  rsync -avz /etc/bifrost/config.json $node:/etc/bifrost/config.json
done

# Restart nodes after config update
for node in node1 node2 node3; do
  ssh $node "systemctl restart bifrost"
done
```

## Updating Configuration

To update configuration in a multinode OSS deployment:

1. Modify the shared config.json file
   * Update the ConfigMap (Kubernetes)
   * Edit the shared file (Docker Compose / bare metal)

2. Restart the nodes
   * Rolling restart is supported - nodes can be restarted one at a time
   * Each node picks up the new configuration on startup

### Kubernetes Rolling Restart

```bash theme={null}
# Update ConfigMap
kubectl apply -f configmap.yaml

# Trigger rolling restart
kubectl rollout restart deployment/bifrost

# Watch the rollout
kubectl rollout status deployment/bifrost
```

### Docker Compose Restart

```bash theme={null}
# After updating config.json
docker-compose restart bifrost-1
docker-compose restart bifrost-2
docker-compose restart bifrost-3
```

## Best Practices

### Use Environment Variables for Secrets

Never put API keys directly in config.json. Use the env. prefix to reference environment variables:

```json theme={null}
{
  "providers": {
    "openai": {
      "keys": [
        {
          "value": "env.OPENAI_API_KEY"
        }
      ]
    }
  }
}
```

Then provide the actual keys via environment variables or Kubernetes secrets.

### Load Balancer Configuration

Always put a load balancer in front of your Bifrost nodes:

* Kubernetes: Use a Service with type: LoadBalancer or an Ingress
* Docker/VMs: Use nginx, HAProxy, or a cloud load balancer

### Health Checks

Configure health checks to ensure traffic only goes to healthy nodes:

* Liveness endpoint: GET /health
* Readiness endpoint: GET /health

### Resource Allocation

For production deployments:

```yaml theme={null}
resources:
  requests:
    cpu: 500m
    memory: 512Mi
  limits:
    cpu: 2000m
    memory: 2Gi
```
