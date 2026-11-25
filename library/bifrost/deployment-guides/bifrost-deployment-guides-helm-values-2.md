---
title: "Values Reference: Server"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/values.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Values Reference: Server."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values-3.md
---

# Values Reference

> Source: https://docs.getbifrost.ai/deployment-guides/helm/values.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Values Reference: Server.

## Server

These map to the [server](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md) block of the rendered config.json. Bifrost reads them once at startup, so a change rolls the pods.

| Parameter | Description | Default |
| - | - | - |
| bifrost.server.readBufferSize | Buffer size in bytes for reading HTTP request headers | 65536 |
| bifrost.server.basePath | URL path prefix Bifrost is served under, e.g. /bifrost | unset (domain root) |
| bifrost.server.bodyBufferPoolLimitBytes | Largest request-body buffer a keep-alive connection keeps for reuse; 0 keeps every buffer. Process-wide: also bounds outbound fasthttp request buffers | 4194304 |
| bifrost.server.pluginDownloadPrivateAllowlist | Hosts, IPs or CIDRs custom plugin downloads may reach despite resolving to a private, loopback, link-local or CGNAT address (all blocked by default to prevent SSRF) | unset |
| bifrost.server.a2aGrpcBaseDomain | Base domain for the Agent Gateway's shared gRPC listener | unset |
| bifrost.server.a2aGrpcPort | Public port advertised for that gRPC listener | unset |
| bifrost.server.a2aAllowPrivatePushCallbacks | Allow Agent push delivery to private addresses (development only) | false |

#### Serving under a path prefix

To host Bifrost at https://example.com/bifrost/ instead of a host of its own, set basePath and point the ingress path at the same prefix:

```yaml theme={null}
bifrost:
  server:
    basePath: "/bifrost"

ingress:
  enabled: true
  className: nginx
  hosts:
    - host: example.com
      paths:
        - path: /bifrost
          pathType: Prefix
  tls:
    - secretName: example-com-tls
      hosts:
        - example.com
```

## Server (cont. 1)

No rewrite annotation is needed: Bifrost accepts requests with or without the prefix, so the ingress may forward or strip it. The dashboard is then at https://example.com/bifrost/ and SDK base URLs become https://example.com/bifrost/v1. Probes stay on /health. Public URLs you set explicitly, such as mcpExternalClientUrl, must include the prefix. See [Serving under a path prefix](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-nginx-reverse-proxy.md) for the prefix rules and OAuth discovery.

## Service

| Parameter | Description | Default |
| - | - | - |
| service.type | ClusterIP, LoadBalancer, or NodePort | ClusterIP |
| service.port | Service port | 8080 |

## Ingress

| Parameter | Description | Default |
| - | - | - |
| ingress.enabled | Enable ingress | false |
| ingress.className | Ingress class (e.g. nginx, traefik) | "" |
| ingress.annotations | Ingress annotations | {} |
| ingress.hosts | Host rules | see values.yaml |
| ingress.tls | TLS configuration | [] |

```yaml theme={null}
ingress:
  enabled: true
  className: nginx
  annotations:
    cert-manager.io/cluster-issuer: letsencrypt-prod
    nginx.ingress.kubernetes.io/proxy-body-size: "100m"
  hosts:
    - host: bifrost.yourdomain.com
      paths:
        - path: /
          pathType: Prefix
  tls:
    - secretName: bifrost-tls
      hosts:
        - bifrost.yourdomain.com
```

## Probes

| Parameter | Description | Default |
| - | - | - |
| livenessProbe.initialDelaySeconds | Seconds before first liveness check | 30 |
| livenessProbe.periodSeconds | Liveness check interval | 30 |
| readinessProbe.initialDelaySeconds | Seconds before first readiness check | 10 |
| readinessProbe.periodSeconds | Readiness check interval | 10 |

Both probes hit GET /health. Keep them on /health even when Bifrost is served under a path prefix: unprefixed paths keep working.

## Graceful Shutdown

Bifrost supports long-lived SSE streaming connections. The default preStop hook and termination grace period let in-flight streams finish before the pod is killed:

| Parameter | Description | Default |
| - | - | - |
| terminationGracePeriodSeconds | Total grace period | 60 |
| lifecycle.preStop.exec.command | Sleep before SIGTERM so load balancer drains | ["sh", "-c", "sleep 15"] |

Increase terminationGracePeriodSeconds if your typical stream responses take longer than 45 seconds.
