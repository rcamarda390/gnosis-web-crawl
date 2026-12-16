---
title: "Bifrost Enterprise Gateway: 4. Policy"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Bifrost Enterprise Gateway: 4. Policy."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-overview.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-overview-3.md
---

# Bifrost Enterprise Gateway

> Source: https://docs.getbifrost.ai/enterprise/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Bifrost Enterprise Gateway: 4. Policy.

## 4. Policy

Decide what each user is allowed to do with the gateway: which providers, which models, what budgets, which MCP tools.

> [card] [Access Profiles](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md)
>
> Reusable provider, model, budget, and rate-limit policies for users, roles, teams, business units, and customers.

> [card] [Virtual MCPs](by-subject/bifrost/enterprise/bifrost-enterprise-virtual-mcps.md)
>
> Curated bundles of MCP tools served at /mcp/\<slug> and attachable to virtual keys and access profiles.

> [card] [Projects](by-subject/bifrost/enterprise/bifrost-enterprise-projects.md)
>
> Per-request scopes with their own access, budget, and reporting line, chosen by the caller with a header.

## 5. Access

Define who can configure the gateway, and limit which rows each operator can see in the dashboard.

> [card] [Teams, Business Units & Customers](by-subject/bifrost/enterprise/bifrost-enterprise-teams-business-units-customers.md)
>
> Hierarchical governance across teams, customers, and business units, layered on top of OSS governance.

> [card] [Role-Based Access Control](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md)
>
> Custom roles with fine-grained permissions across every Bifrost resource.

> [card] [Data Access Control](by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md)
>
> Scope what each role sees to its own data, its team, business unit, or customer, or everything.

## 6. Deploy at scale

Once policy and access are wired up, move from a single-node install to a clustered, geo-redundant production deployment.

> [card] [Clustering](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md)
>
> High-availability clustering with automatic service discovery, gossip-based state sync, and zero-downtime rolling deployments.

> [card] [Adaptive Routing](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview.md)
>
> Live provider and key health picks where each request goes; failing providers and refused keys lose traffic until they recover.

> [card] [Circuit Breaker](by-subject/bifrost/enterprise/bifrost-enterprise-circuit-breaker.md)
>
> Automatic failover to a backup provider when a primary endpoint signals degradation via response headers.

> [card] [In-VPC Deployments](by-subject/bifrost/enterprise/bifrost-enterprise-invpc-deployments.md)
>
> Deploy entirely within your private cloud with no traffic crossing public network boundaries.

### Cloud-specific deployment guides

> [card] [AWS](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-aws.md)
>
> Deploy on EKS or ECS with IRSA / IAM Task Roles for cloud-native authentication.

> [card] [GCP](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-gcp.md)
>
> Deploy on GKE with Workload Identity for keyless service account access.

> [card] [Azure](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-azure.md)
>
> Deploy on AKS with Azure Workload Identity Federation.

> [card] [On-Premise](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-on-premise.md)
>
> Air-gapped or self-hosted deployments with Docker credentials.

## 7. Extend

For workflows the built-in features don't cover, write a custom plugin.

> [card] [Writing Go Plugins](by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md)
>
> Build native plugins for organization-specific workflows and business logic.

## Security & compliance

> [card] [Security Posture](by-subject/bifrost/general/bifrost-security.md)
>
> Encryption at rest and in transit, vulnerability scanning, dependency management, and secure defaults.

## Stay current

> [card] [Release cadence](by-subject/bifrost/enterprise/bifrost-enterprise-release-cadence.md)
>
> How Enterprise releases are versioned and shipped.

> [card] [Migration guides](by-subject/bifrost/enterprise/bifrost-enterprise-migration-guides-v1-4-0.md)
>
> Step-by-step upgrade instructions for major versions.
