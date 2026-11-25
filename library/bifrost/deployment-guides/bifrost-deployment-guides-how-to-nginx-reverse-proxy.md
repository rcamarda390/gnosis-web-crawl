---
title: "Nginx reverse proxy"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/how-to/nginx-reverse-proxy.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Nginx reverse proxy."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-nginx-reverse-proxy-2.md
---

# Nginx reverse proxy

> Source: https://docs.getbifrost.ai/deployment-guides/how-to/nginx-reverse-proxy.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Nginx reverse proxy.

> Run Bifrost behind NGINX with streaming-safe settings for SSE and WebSocket traffic

This guide shows how to put NGINX in front of Bifrost for TLS termination, centralized routing, and load balancing.

> [!NOTE]
>
> Incoming reverse-proxy behavior is configured in your infrastructure layer (NGINX/Ingress), not in config.json. The one exception is serving Bifrost under a path prefix, which also needs server.base_path (see Serving under a path prefix).

## When to use this setup

* You want HTTPS termination in front of Bifrost.
* You run multiple Bifrost replicas and want L7 load balancing.
* You need one stable gateway URL for SDKs and agent clients.

## Docker Compose deployment

Use this when Bifrost and NGINX run as services in the same Compose project.

```yaml theme={null}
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
    expose:
      - "8080"

  bifrost-2:
    image: maximhq/bifrost:latest
    expose:
      - "8080"

  bifrost-3:
    image: maximhq/bifrost:latest
    expose:
      - "8080"
```

```nginx theme={null}
events {
    worker_connections 1024;
}

http {
    upstream bifrost_backend {
        least_conn;
        server bifrost-1:8080;
        server bifrost-2:8080;
        server bifrost-3:8080;
    }

    server {
        listen 80;

        location / {
            proxy_pass http://bifrost_backend;

            # Preserve original request context
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;

            # Keep streaming responses stable
            proxy_http_version 1.1;
            proxy_buffering off;
            proxy_request_buffering off;
            proxy_read_timeout 300s;
            proxy_send_timeout 300s;
        }
    }
}
```

If you expose WebSocket traffic through the same endpoint, add upgrade headers in the same location / block:

```nginx theme={null}
proxy_set_header Upgrade $http_upgrade;
proxy_set_header Connection "upgrade";
```

## VM or bare-metal deployment

Use the same NGINX location / settings as above, and point upstream servers to hostnames/IPs reachable from that VM.

If you terminate TLS directly on NGINX, add:

```nginx theme={null}
listen 443 ssl;
server_name bifrost.example.com;
ssl_certificate /etc/nginx/certs/fullchain.pem;
ssl_certificate_key /etc/nginx/certs/privkey.pem;
```

## Kubernetes (NGINX Ingress)

If you deploy with Helm, use Ingress values instead of a standalone NGINX config:

```yaml theme={null}
ingress:
  enabled: true
  className: nginx
  annotations:
    cert-manager.io/cluster-issuer: letsencrypt-prod
    nginx.ingress.kubernetes.io/proxy-body-size: "100m"
    nginx.ingress.kubernetes.io/proxy-read-timeout: "300"
    nginx.ingress.kubernetes.io/proxy-send-timeout: "300"
    nginx.ingress.kubernetes.io/proxy-buffering: "off"
  hosts:
    - host: bifrost.example.com
      paths:
        - path: /
          pathType: Prefix
  tls:
    - secretName: bifrost-tls
      hosts:
        - bifrost.example.com
```
