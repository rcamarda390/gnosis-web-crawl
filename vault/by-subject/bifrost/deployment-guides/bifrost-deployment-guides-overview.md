---
title: "Deploy Bifrost"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Deploy Bifrost."
relates_to: ["bifrost-deployment-guides-overview-2"]
---

# Deploy Bifrost

> Source: https://docs.getbifrost.ai/deployment-guides/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Deploy Bifrost.

> Choose where to run Bifrost and follow the deployment path for that platform

Bifrost runs as a long-running Linux container. To deploy it, choose a container platform, decide where Bifrost will store its configuration and logs, provide its secrets, and expose its HTTP port.

Start with [Bifrost Deployment Requirements](/deployment-guides/runtime-contract) to understand the image, storage, database, ports, health checks, and scaling behavior. Then use the guide for your platform.

## Deployment support matrix

| Platform | Guide | Typical deployment |
| - | - | - |
| Kubernetes | [Helm](/deployment-guides/helm) | Deploy the official chart to any compatible Kubernetes cluster |
| Amazon EKS | [EKS](/deployment-guides/platforms/eks) | Deploy the Helm chart to an existing EKS cluster |
| Google Kubernetes Engine | [GKE](/deployment-guides/platforms/gke) | Deploy the Helm chart to an existing GKE cluster |
| Azure Kubernetes Service | [AKS](/deployment-guides/platforms/aks) | Deploy the Helm chart to an existing AKS cluster |
| Amazon ECS | [ECS](/deployment-guides/ecs) | Run the Bifrost image as an ECS service |
| Google Cloud Run | [Cloud Run](/deployment-guides/platforms/cloud-run) | Run one Bifrost service with PostgreSQL-backed storage |
| Render | [Render](/deployment-guides/platforms/render) | Run one web service with a persistent disk or PostgreSQL |
| Railway | [Railway](/deployment-guides/platforms/railway) | Run one service with a volume or PostgreSQL |
| Fly.io | [Fly.io](/deployment-guides/fly) | Run one Machine with a Fly Volume or PostgreSQL |
| Terraform | [Terraform module](/deployment-guides/k8s) | Create a supported cloud or Kubernetes deployment from code |
| Docker or a VM | [Docker setup](/quickstart/gateway/setting-up#docker) | Run the image directly with a mounted data directory |

The Kubernetes guides begin with an existing cluster. If you need to create a cluster, each page links to the cloud provider's setup documentation before continuing with the Bifrost installation.

## Choose where Bifrost stores data

Bifrost stores provider configuration, encrypted credentials, application settings, and request logs. Choose one of these storage models before deploying:

| Deployment | Storage setup |
| - | - |
| One OSS Bifrost instance using SQLite | SQLite in a persistent `/app/data` directory |
| One instance using PostgreSQL for both stores | A reachable PostgreSQL 16 or later database; no persistent Bifrost `/app/data` volume |
| Several OSS instances | The same file-only `config.json` and secrets on every instance; use PostgreSQL for shared logs when logging is enabled |
| Bifrost Enterprise | PostgreSQL 16 or later for both the configuration store and log store |

When using PostgreSQL, Bifrost requires version 16 or later. It can be an existing database, a self-managed server, or a managed database such as Amazon RDS, Google Cloud SQL, Azure Database for PostgreSQL, Render Postgres, or Railway Postgres. Use whichever service fits your infrastructure and connect Bifrost using the host, port, database name, username, password, and TLS mode.

When both `config_store` and `logs_store` use PostgreSQL, Bifrost does not use SQLite and does not need persistent storage mounted at `/app/data`. The application directory and `config.json` must still be available to the running container.

<Warning>
  Bifrost Enterprise does not support SQLite. Configure both Enterprise stores with PostgreSQL 16 or later. SQLite is available only for OSS deployments and belongs to one Bifrost process; do not mount the same SQLite database into several containers. OSS instances using a shared PostgreSQL configuration store also do not automatically update each other's in-memory configuration; use the [OSS multinode setup](/deployment-guides/how-to/multinode) or Enterprise clustering.
</Warning>
