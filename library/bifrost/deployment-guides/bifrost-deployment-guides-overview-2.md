---
title: "Deploy Bifrost: Choose where Bifrost stores data"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Deploy Bifrost: Choose where Bifrost stores data."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-overview.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-overview-3.md
---

# Deploy Bifrost

> Source: https://docs.getbifrost.ai/deployment-guides/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deploy Bifrost: Choose where Bifrost stores data.

## Choose where Bifrost stores data

Bifrost stores provider configuration, encrypted credentials, application settings, and request logs. Choose one of these storage models before deploying:

| Deployment | Storage setup |
| - | - |
| One OSS Bifrost instance using SQLite | SQLite in a persistent /app/data directory |
| One instance using PostgreSQL for both stores | A reachable PostgreSQL 16 or later database; no persistent Bifrost /app/data volume |
| Several OSS instances | The same file-only config.json and secrets on every instance; use PostgreSQL for shared logs when logging is enabled |
| Bifrost Enterprise | PostgreSQL 16 or later for both the configuration store and log store |

When using PostgreSQL, Bifrost requires version 16 or later. It can be an existing database, a self-managed server, or a managed database such as Amazon RDS, Google Cloud SQL, Azure Database for PostgreSQL, Render Postgres, or Railway Postgres. Use whichever service fits your infrastructure and connect Bifrost using the host, port, database name, username, password, and TLS mode.

When both config_store and logs_store use PostgreSQL, Bifrost does not use SQLite and does not need persistent storage mounted at /app/data. The application directory and config.json must still be available to the running container.

> [!WARNING]
>
> Bifrost Enterprise does not support SQLite. Configure both Enterprise stores with PostgreSQL 16 or later. SQLite is available only for OSS deployments and belongs to one Bifrost process; do not mount the same SQLite database into several containers. OSS instances using a shared PostgreSQL configuration store also do not automatically update each other's in-memory configuration; use the [OSS multinode setup](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-multinode.md) or Enterprise clustering.

## Prepare configuration and secrets

Every deployment needs:

* A versioned Bifrost image.
* An application directory at /app/data; persist it only for an OSS deployment whose configuration store or log store uses SQLite.
* A stable encryption key when persisted credentials are encrypted.
* Credentials for the LLM providers and integrations you configure.
* Database connection values when using PostgreSQL.
* Network access to the database, model providers, MCP servers, and observability endpoints in your configuration.

Kubernetes users normally place these values in Helm values and Kubernetes Secrets. Hosted-container users normally supply them as environment variables and secret values. See [Bifrost Deployment Requirements](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-runtime-contract.md) for the exact names and defaults.

## Expose Bifrost

Bifrost listens for HTTP traffic on port 8080 by default and provides GET /health on the same port. You can place it behind any ingress, gateway, reverse proxy, or load balancer that:

* Routes traffic to the Bifrost HTTP port.
* Forwards streaming responses without buffering them.
* Allows long-lived requests.
* Supports WebSocket upgrades when you use the Realtime or WebSocket APIs.
* Preserves the host and forwarded-protocol headers when TLS terminates at the proxy.

The platform guides show one example for exposing the service. You can replace that example with another compatible implementation.
