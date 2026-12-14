---
title: "Routing"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routing."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-routing-2.md
---

# Routing

> Source: https://docs.getbifrost.ai/features/governance/routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routing.

> Direct requests to specific AI models, providers, and keys using Virtual Keys.

> [!NOTE]
>
> Looking for comprehensive provider routing documentation?
>
> For a detailed guide covering governance-based routing, adaptive load balancing, Model Catalog, and how they interact, see the [Provider Routing Guide](by-subject/bifrost/providers/bifrost-providers-provider-routing.md).
>
> This page focuses specifically on configuring governance routing via Virtual Keys.

## Overview

Bifrost's governance-based routing capabilities offer granular control over how requests are directed to different AI models and providers through Virtual Key configuration. By configuring routing rules on a Virtual Key, you can enforce which providers and models are accessible, implement weighted load balancing strategies, create automatic fallbacks, and restrict access to specific provider API keys.

This powerful feature enables key use cases like:

* Resilience & Failover: Automatically fall back to a secondary provider if the primary one fails.
* Environment Separation: Dedicate specific virtual keys to development, testing, and production environments with different provider and key access.
* Cost Management: Route traffic to cheaper models or providers based on weights to optimize costs.
* Fine-grained Access Control: Ensure that different teams or applications only use the models and API keys they are explicitly permitted to.

> [!NOTE]
>
> This page covers static governance routing through Virtual Key provider configuration. If you want routing decisions to depend on runtime request attributes such as headers, budgets, or request-content complexity, use [Routing Rules](by-subject/bifrost/providers/bifrost-providers-routing-rules.md). For complexity-based tiering specifically, see [Complexity Router](by-subject/bifrost/features/bifrost-features-complexity-router.md).

## Provider/Model Restrictions

Virtual Keys can be restricted to use only specific provider/models. When provider/model restrictions are configured, the VK can only access those designated provider/models, providing fine-grained control over which provider/models different users or applications can utilize.

How It Works:

* No Provider Configs (default): VK blocks all providers (deny-by-default). You must add provider configurations to allow traffic.
* With Provider Configs: VK limited to only the specified provider/models. Configured providers participate in weighted load balancing only if their weight is set to a numeric value, while providers with weight: null remain configured but are opted out of weighted selection.

Model Validation:
When you configure provider restrictions on a Virtual Key, Bifrost validates that the requested model is allowed for the selected provider:

* allowed_models: ["*"]: Allow all models supported by the provider (uses the Model Catalog for validation).
* Empty allowed_models: Deny all models (deny-by-default).
* Explicit model list: Only those specific models are permitted.
* Model Catalog Sync: On startup and provider updates, Bifrost calls each provider's list models API. If this fails, you'll see a warning: {"level":"warn","message":"failed to list models for provider <name>: failed to execute HTTP request to provider API"}

> [!NOTE]
>
> Cross-provider routing does NOT happen automatically. For example, requests for gpt-4o will NOT be routed to Anthropic unless you explicitly add "gpt-4o" to Anthropic's allowed_models in the Virtual Key configuration. Each provider only handles models it actually supports (determined by the Model Catalog).
