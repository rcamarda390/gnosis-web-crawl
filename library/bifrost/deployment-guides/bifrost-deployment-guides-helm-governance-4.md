---
title: "Governance: Routing Rules"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/governance.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Governance: Routing Rules."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-governance.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-governance-3.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-governance-5.md
---

# Governance

> Source: https://docs.getbifrost.ai/deployment-guides/helm/governance.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Governance: Routing Rules.

## Routing Rules

CEL-expression-based routing rules redirect requests to different providers or models based on request attributes.

| Field | Description |
| - | - |
| cel_expression | CEL expression evaluated against the request; if true, rule fires |
| targets | Provider/model targets with weights |
| fallbacks | Fallback chain tried if all targets fail. Each entry is a provider/model string (provider/ keeps the incoming model), or an object { provider, model, provider_key_name } that also pins a provider key |
| scope | global, team, customer, or virtual_key |
| scope_id | Required for non-global scopes |
| priority | Lower number = evaluated first |

## Routing Rules (cont. 1)

```yaml theme={null}
bifrost:
  governance:
    routingRules:
      # Route all GPT requests to Azure
      - id: "route-gpt-to-azure"
        name: "GPT → Azure"
        description: "Route all GPT model requests to Azure OpenAI"
        enabled: true
        cel_expression: "model.startsWith('gpt-')"
        targets:
          - provider: "azure"   # no model: keep the requested model
            weight: 1.0
        fallbacks: ["openai/"]  # "provider/" keeps the requested model
        scope: "global"
        priority: 0

      # Route heavy models to a slower but cheaper provider
      - id: "route-heavy-to-groq"
        name: "Large context → Groq"
        enabled: true
        cel_expression: "model == 'gpt-4o' && request_body.max_tokens > 4000"
        targets:
          - provider: "groq"
            model: "llama-3.3-70b-versatile"
            weight: 1.0
        fallbacks:
          - "openai/gpt-4o"
          - provider: "azure"            # object form pins a provider key for this fallback
            model: "gpt-4o"
            provider_key_name: "azure-eu"
        scope: "global"
        priority: 1

      # Team-scoped rule
      - id: "route-ml-team-bedrock"
        name: "ML Team → Bedrock"
        enabled: true
        cel_expression: "true"    # match all requests for this scope
        targets:
          - provider: "bedrock"
            weight: 1.0
        fallbacks: ["openai/"]
        scope: "team"
        scope_id: "team-ml"
        priority: 0
```

## Complexity Router Configuration

> [!WARNING]
>
> Deprecated. complexityAnalyzerConfig and the complexity_tier routing-rule variable will be replaced by Routers in Bifrost v3.0.0. Existing values keep working until then, and v3.0.0 will migrate them to routers. We recommend declaring Model Routers for both existing and new setups; they take the same settings. See [Moving from the Complexity Router](https://docs.getbifrost.ai/features/routers.md#moving-from-the-complexity-router).

If you use complexity_tier in routing rules, choose a decision model or Semantic as the primary classifier in Helm. The chart renders this block to governance.complexity_analyzer_config in config.json. The decision model is Typesafe Jev by default, or any decision model reachable through /v1/decisions (for example gpt-6-luna on openai, Clef on cloudflare, or Laya or Nimble served by a custom provider with base_provider_type: typesafe); it uses that provider's enabled key. Semantic needs an embedding provider and reference phrases.

Omit this block, or leave complexityAnalyzerConfig: null, to leave complexity classification disabled. To enable it, supply all three keywords lists. They are required by the current config shape even when the decision model is primary, though it does not use the phrases. In the default split mode, supplied phrases merge with stored built-in defaults; with sourceOfTruth: config.json, the supplied lists are the complete phrase set.

For a decision model as the primary classifier:
