---
title: "Bifrost Enterprise Gateway: 3. Safety"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Bifrost Enterprise Gateway: 3. Safety."
relates_to: ["bifrost-enterprise-overview", "bifrost-enterprise-overview-3"]
---

# Bifrost Enterprise Gateway

> Source: https://docs.getbifrost.ai/enterprise/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Bifrost Enterprise Gateway: 3. Safety.

## 3. Safety

Apply content guardrails so unsafe input and output are caught before they reach your models or your users.

<Card title="Guardrails" icon="road-barrier" href="/enterprise/guardrails">
  Content safety, PII detection, secrets detection, and redaction with native checks plus Presidio, Azure AI Language PII, AWS Bedrock Guardrails, Azure Content Safety, Google Model Armor, CrowdStrike AIDR, Gray Swan, and Patronus AI.
</Card>

Out-of-the-box building blocks:

<CardGroup cols={2}>
  <Card title="Secrets detection" icon="key" href="/enterprise/guardrails/secrets-detection">
    Catch API keys, credentials, and tokens in prompts and completions before they leave your perimeter.
  </Card>

  <Card title="Custom regex" icon="code" href="/enterprise/guardrails/custom-regex">
    Define organization-specific patterns for redaction or rejection.
  </Card>
</CardGroup>

***

## 4. Policy

Decide what each user is allowed to do with the gateway: which providers, which models, what budgets, which MCP tools.

<CardGroup cols={2}>
  <Card title="Access Profiles" icon="id-card" href="/enterprise/access-profiles">
    Reusable provider, model, budget, and rate-limit policies. Auto-allocate virtual keys to users at scale.
  </Card>

  <Card title="Virtual MCPs" icon="layer-group" href="/enterprise/virtual-mcps">
    Curated bundles of MCP tools served at /mcp/\<slug> and attachable to virtual keys and access profiles.
  </Card>

  <Card title="Projects" icon="diagram-project" href="/enterprise/projects">
    Per-request scopes with their own access, budget, and reporting line, chosen by the caller with a header.
  </Card>
</CardGroup>

***

## 5. Access

Define who can configure the gateway, and limit which rows each operator can see in the dashboard.

<CardGroup cols={2}>
  <Card title="Advanced Governance" icon="shield-check" href="/enterprise/advanced-governance">
    Hierarchical governance across teams, customers, and business units, layered on top of OSS governance.
  </Card>

  <Card title="Role-Based Access Control" icon="user-shield" href="/enterprise/rbac">
    Custom roles with fine-grained permissions across every Bifrost resource.
  </Card>

  <Card title="Data Access Control" icon="user-shield" href="/enterprise/data-access-control">
    Row-level scope (own / team / all) so different operators see only what their role entitles them to.
  </Card>
</CardGroup>

***

## 6. Deploy at scale

Once policy and access are wired up, move from a single-node install to a clustered, geo-redundant production deployment.

<CardGroup cols={2}>
  <Card title="Clustering" icon="circle-nodes" href="/enterprise/clustering">
    High-availability clustering with automatic service discovery, gossip-based state sync, and zero-downtime rolling deployments.
  </Card>

  <Card title="Adaptive Load Balancing" icon="brain" href="/enterprise/adaptive-load-balancing">
    Predictive scaling with real-time provider health monitoring; traffic shifts automatically to the fastest available upstream.
  </Card>

  <Card title="Circuit Breaker" icon="shield" href="/enterprise/circuit-breaker">
    Automatic failover to a backup provider when a primary endpoint signals degradation via response headers.
  </Card>

  <Card title="In-VPC Deployments" icon="cloud" href="/enterprise/invpc-deployments">
    Deploy entirely within your private cloud with no traffic crossing public network boundaries.
  </Card>
</CardGroup>

### Cloud-specific deployment guides

<CardGroup cols={2}>
  <Card title="AWS" icon="aws" href="/deployment-guides/enterprise/aws">
    Deploy on EKS or ECS with IRSA / IAM Task Roles for cloud-native authentication.
  </Card>

  <Card title="GCP" icon="google" href="/deployment-guides/enterprise/gcp">
    Deploy on GKE with Workload Identity for keyless service account access.
  </Card>

  <Card title="Azure" icon="microsoft" href="/deployment-guides/enterprise/azure">
    Deploy on AKS with Azure Workload Identity Federation.
  </Card>

  <Card title="On-Premise" icon="server" href="/deployment-guides/enterprise/on-premise">
    Air-gapped or self-hosted deployments with Docker credentials.
  </Card>
</CardGroup>

***
