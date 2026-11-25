---
title: "Bifrost Deployment Requirements"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/runtime-contract.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Bifrost Deployment Requirements."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-runtime-contract-2.md
---

# Bifrost Deployment Requirements

> Source: https://docs.getbifrost.ai/deployment-guides/runtime-contract.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Bifrost Deployment Requirements.

> The container, storage, configuration, networking, health, and scaling details needed to deploy Bifrost

This page describes the information your platform needs to run Bifrost. Use it together with the guide for [Kubernetes](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm.md), [EKS](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-eks.md), [GKE](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-gke.md), [AKS](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-aks.md), [ECS](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs.md), or another container platform.

## What you will deploy

Bifrost is distributed as a Linux container image:

```text theme={null}
docker.io/maximhq/bifrost:<BIFROST_VERSION>
```

Enterprise customers use the image repository and credentials supplied by Maxim. Pin a version or image digest so that an earlier release remains available for rollback.

The published image supports linux/amd64 and linux/arm64. It runs as user 1000, listens on HTTP port 8080, and stores local application data under /app/data.

The image starts Bifrost with:

```text theme={null}
/app/main -app-dir "$APP_DIR" -port "$APP_PORT" -host "$APP_HOST" -log-level "$LOG_LEVEL" -log-style "$LOG_STYLE"
```

Keep the supplied entrypoint unless your own wrapper prepares /app/data, forwards termination signals, and starts /app/docker-entrypoint.sh with exec.

## Choose storage

OSS Bifrost can store application configuration in SQLite or PostgreSQL, and request logs in SQLite, PostgreSQL, or ClickHouse. Bifrost Enterprise requires PostgreSQL 16 or later for the config store and does not support SQLite; the logs store may use PostgreSQL 16+ or ClickHouse.

> [!NOTE]
>
> Persistent /app/data storage is used only when the configuration store or log store uses SQLite. When both stores use PostgreSQL, Bifrost does not create or use the SQLite databases and the Helm chart does not create the Bifrost data PVC. The container still needs access to its application directory and config.json during startup.

## SQLite

SQLite is an OSS-only option. It is the OSS default and works for one Bifrost instance. Mount a writable persistent volume at /app/data so that configuration and logs survive a container replacement.

Keep one Bifrost process attached to each SQLite database. A shared SQLite file cannot be used to coordinate several replicas.

## PostgreSQL

Bifrost requires PostgreSQL 16 or later. Startup fails when the configured PostgreSQL server is older than version 16. Use PostgreSQL when Bifrost runs on ephemeral compute, when you prefer an external database, or for every Enterprise deployment.

Configure both config_store and logs_store as PostgreSQL to remove SQLite from the deployment. Enterprise deployments must use PostgreSQL for the config store; the logs store may use PostgreSQL or ClickHouse. With Helm, storage.mode: postgres makes both enabled stores inherit PostgreSQL unless a per-store type override selects another backend.

The database may be hosted anywhere that Bifrost can reach. Common choices include an existing PostgreSQL server, Amazon RDS or Aurora PostgreSQL, Google Cloud SQL, Azure Database for PostgreSQL, and provider-hosted PostgreSQL services.

Provide these values to Bifrost:

| Value | Example | Description |
| - | - | - |
| Host | postgres.example.internal | DNS name or IP reachable from the Bifrost container |
| Port | 5432 | PostgreSQL TCP port |
| Database | bifrost | Existing UTF8 database used by Bifrost |
| User | bifrost | Login role used by the application and migrations |
| Password | Kubernetes Secret or secret environment value | Password for the application role |
| TLS mode | require | PostgreSQL sslmode supported by the selected server |

The database role must be able to connect and run Bifrost's schema migrations. Give it ownership of the Bifrost database or schema, or equivalent permissions to create and alter tables and indexes and to select, insert, update, and delete Bifrost data.

Bifrost runs migrations during startup. Several starting nodes coordinate migrations using a PostgreSQL advisory lock. A failed connection or migration prevents startup.
