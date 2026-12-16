---
title: "Deploy Bifrost"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Deploy Bifrost."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-overview-2.md
---

# Deploy Bifrost

> Source: https://docs.getbifrost.ai/deployment-guides/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deploy Bifrost.

> Choose where to run Bifrost and follow the deployment path for that platform

Bifrost runs as a long-running Linux container. To deploy it, choose a container platform, decide where Bifrost will store its configuration and logs, provide its secrets, and expose its HTTP port.

Start with [Bifrost Deployment Requirements](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-runtime-contract.md) to understand the image, storage, database, ports, health checks, and scaling behavior. Then use the guide for your platform.

## Deployment support matrix

| Platform | Guide | Typical deployment |
| - | - | - |
| Kubernetes | [Helm](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm.md) | Deploy the official chart to any compatible Kubernetes cluster |
| Amazon EKS | [EKS](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-eks.md) | Deploy the Helm chart to an existing EKS cluster |
| Google Kubernetes Engine | [GKE](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-gke.md) | Deploy the Helm chart to an existing GKE cluster |
| Azure Kubernetes Service | [AKS](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-aks.md) | Deploy the Helm chart to an existing AKS cluster |
| Amazon ECS | [ECS](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-ecs.md) | Run the Bifrost image as an ECS service |
| Google Cloud Run | [Cloud Run](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-cloud-run.md) | Run one Bifrost service with PostgreSQL-backed storage |
| Render | [Render](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-render.md) | Run one web service with a persistent disk or PostgreSQL |
| Railway | [Railway](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-railway.md) | Run one service with a volume or PostgreSQL |
| Fly.io | [Fly.io](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-fly.md) | Run one Machine with a Fly Volume or PostgreSQL |
| Terraform | [Terraform module](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-k8s.md) | Create a supported cloud or Kubernetes deployment from code |
| Docker or a VM | [Docker setup](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up.md) | Run the image directly with a mounted data directory |

The Kubernetes guides begin with an existing cluster. If you need to create a cluster, each page links to the cloud provider's setup documentation before continuing with the Bifrost installation.
