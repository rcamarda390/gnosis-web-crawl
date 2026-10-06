---
title: "Bifrost Deployment Requirements: Minimal Kubernetes values"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/runtime-contract.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Bifrost Deployment Requirements: Minimal Kubernetes values."
relates_to: ["bifrost-deployment-guides-runtime-contract", "bifrost-deployment-guides-runtime-contract-2", "bifrost-deployment-guides-runtime-contract-4"]
---

# Bifrost Deployment Requirements

> Source: https://docs.getbifrost.ai/deployment-guides/runtime-contract.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Bifrost Deployment Requirements: Minimal Kubernetes values.

## Minimal Kubernetes values

For one OSS instance with SQLite and persistent `/app/data`:

```yaml theme={null}
image:
  tag: "<BIFROST_VERSION>"

replicaCount: 1

storage:
  mode: sqlite

bifrost:
  encryptionKeySecret:
    name: bifrost-encryption
    key: encryption-key
```

For one instance connected to PostgreSQL:

```yaml theme={null}
image:
  tag: "<BIFROST_VERSION>"

replicaCount: 1

storage:
  mode: postgres

postgresql:
  enabled: false
  external:
    enabled: true
    host: "<POSTGRES_HOST>"
    port: 5432
    user: bifrost
    database: bifrost
    sslMode: require
    existingSecret: postgres-credentials
    passwordKey: password

bifrost:
  encryptionKeySecret:
    name: bifrost-encryption
    key: encryption-key
```

The [Helm guide](/deployment-guides/helm) shows how to create the Secrets, install the chart, and verify the pods.

This PostgreSQL-only configuration renders a Kubernetes `Deployment` without the Bifrost SQLite PVC. Its application directory uses the container filesystem for startup configuration and other non-durable runtime files; PostgreSQL holds the durable configuration and logs.

## Networking

Bifrost serves the API, dashboard, health endpoint, and metrics from one HTTP listener.

| Traffic | Port and protocol | Where it is used |
| - | - | - |
| API and dashboard | `8080/TCP`, HTTP | Clients, ingress, gateway, or load balancer |
| Health check | `GET /health` on the HTTP port | Container platform, Kubernetes probes, and load balancer |
| Prometheus metrics | `GET /metrics` on the HTTP port | Monitoring system when Prometheus telemetry is enabled |
| Enterprise membership | `10101/TCP` and `10101/UDP` | Communication between Enterprise mesh replicas |
| Enterprise application sync | `10102/TCP`, gRPC | Communication between Enterprise mesh replicas |

The HTTP frontend should:

* Forward server-sent events as they arrive instead of buffering them.
* Allow requests to remain open for the expected duration of streamed responses.
* Support WebSocket upgrades when the Realtime or WebSocket APIs are used.
* Preserve `Host`, `X-Forwarded-For`, and `X-Forwarded-Proto` when it terminates TLS.
* Accept the configured request size. `client.max_request_body_size_mb` defaults to `100` MB.

Bifrost serves HTTP inside the container. Terminate TLS at the platform endpoint, ingress, gateway, or reverse proxy before exposing it to users.

Bifrost also needs outbound DNS and network access to every model provider, PostgreSQL server, MCP server, vector store, identity system, and observability endpoint configured for the deployment.

## Health checks and shutdown

`GET /health` returns `200` after Bifrost is ready. By default, it also checks the configured config, log, and vector stores and returns `503` when one of those checks fails.

The Helm chart uses these probe settings:

* Readiness begins after 10 seconds, runs every 10 seconds, and times out after 5 seconds.
* Liveness begins after 30 seconds, runs every 30 seconds, and times out after 5 seconds.
* The pod receives a 60-second termination grace period, including a 15-second pre-stop delay.
* Bifrost allows up to 30 seconds for internal shutdown cleanup after `SIGTERM` or `SIGINT`.

Increase the startup allowance if the database or migrations take longer. Keep traffic away from a new container until `/health` returns `200`.
