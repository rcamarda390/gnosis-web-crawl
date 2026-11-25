---
title: "Migrating to Enterprise v1.4.0: Breaking Change A: New gRPC Cluster Transport Port"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/migration-guides/v1.4.0.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Migrating to Enterprise v1.4.0: Breaking Change A: New gRPC Cluster Transport Port."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-migration-guides-v1-4-0.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-migration-guides-v1-4-0-3.md
---

# Migrating to Enterprise v1.4.0

> Source: https://docs.getbifrost.ai/enterprise/migration-guides/v1.4.0.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrating to Enterprise v1.4.0: Breaking Change A: New gRPC Cluster Transport Port.

## Breaking Change A: New gRPC Cluster Transport Port

Enterprise v1.4.0 introduces a dedicated gRPC counter-sync transport that runs alongside the existing memberlist gossip layer. Application messages (config sync, governance counters, routing rules, all replicated entity types) now travel over gRPC; gossip continues to handle membership and liveness only.

| Transport | Default port | Carries |
| - | - | - |
| Memberlist gossip | 10101/TCP and 10101/UDP | Membership, liveness, region metadata |
| gRPC counter sync | 10102/TCP | All application messages and counter sync |

You must open 10102/TCP peer-to-peer between every cluster node before rolling out v1.4.0. NetworkPolicies, security groups, firewall rules, and Helm/Kubernetes manifests all need to be updated.

Before (Kubernetes StatefulSet):

```yaml theme={null}
ports:
  - containerPort: 8080
    name: http
  - containerPort: 10101
    name: gossip
```

After:

```yaml theme={null}
ports:
  - containerPort: 8080
    name: http
  - containerPort: 10101
    name: gossip
  - containerPort: 10102
    name: grpc
```

Apply the same addition to your headless Service. See the updated [Clustering documentation](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md) for full manifests.

> [!NOTE]
>
> If you deploy via Helm, upgrade to Bifrost chart >= 2.1.14 before rolling out v1.4.0. Earlier chart versions don't expose the 10102/TCP gRPC port on the StatefulSet or headless Service, so cluster nodes won't be able to reach each other for counter-sync. The chart's [cluster values](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-cluster.md) include the grpc.port field by default.

Optional cluster_config.grpc block (defaults shown):

```json theme={null}
{
  "cluster_config": {
    "enabled": true,
    "grpc": {
      "port": 10102,
      "dial_timeout_seconds": 5
    }
  }
}
```

## Breaking Change B: Token-Driven OIDC Group Restriction

Earlier Enterprise versions enriched team membership with platform-wide group lookups against the IdP directory API (Okta, Entra, Google, Keycloak, SailPoint, Zitadel). v1.4.0 removes this enrichment. Team attachment is now driven exclusively by the group claims already present in the IdP token.

Why it changed: the old behavior could leak group membership across tenants in multi-tenant IdP setups, and made unnecessary directory API calls for every login.

What this means for you:

* If your IdP issues tokens with groups (or your configured teamIdsField) populated, no action is needed.
* If you relied on Bifrost calling back into the IdP to fetch additional group membership beyond what the token carried, you must update your IdP token configuration to include the relevant groups in the token claims directly.

How to verify: decode an SSO login token (any JWT decoder) and confirm the field configured in teamIdsField is present and contains the expected group IDs. Add it as a token claim in your IdP if it isn't.

## Breaking Change C: Helm Chart - key_ids is the canonical field

The Helm chart now uses key_ids everywhere allowed_keys was previously accepted, mirroring the OSS rename. If you have existing Helm values.yaml files using the old field name in virtual key configurations, update them.

Before:

```yaml theme={null}
bifrost:
  governance:
    virtualKeys:
      - id: "vk-prod"
        provider_configs:
          - provider: "openai"
            allowed_keys: ["openai-prod"]
```

After:

```yaml theme={null}
bifrost:
  governance:
    virtualKeys:
      - id: "vk-prod"
        provider_configs:
          - provider: "openai"
            key_ids: ["openai-prod"]
            allowed_models: ["*"]
```
