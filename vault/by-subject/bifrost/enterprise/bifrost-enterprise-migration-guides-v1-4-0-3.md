---
title: "Migrating to Enterprise v1.4.0: Breaking Change D: Helm Chart - Composable Enterprise Overlays"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/migration-guides/v1.4.0.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating to Enterprise v1.4.0: Breaking Change D: Helm Chart - Composable Enterprise Overlays."
relates_to: ["bifrost-enterprise-migration-guides-v1-4-0", "bifrost-enterprise-migration-guides-v1-4-0-2", "bifrost-enterprise-migration-guides-v1-4-0-4"]
---

# Migrating to Enterprise v1.4.0

> Source: https://docs.getbifrost.ai/enterprise/migration-guides/v1.4.0.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating to Enterprise v1.4.0: Breaking Change D: Helm Chart - Composable Enterprise Overlays.

## Breaking Change D: Helm Chart - Composable Enterprise Overlays

Enterprise-specific Helm configuration now ships as **composable overlay files** rather than a monolithic `values.yaml`. The chart includes overlay templates for guardrails, organizational governance, access profiles, customer budgets, teams, multi-customer governance, and OIDC/SSO. Mix and match overlays for the capabilities you need.

If your existing Helm install bakes everything into a single `values.yaml`, it will continue to work; the overlay files are an additive convention. New deployments should follow the overlay pattern - see the [Helm deployment guide](/deployment-guides/helm) for the current layout.

***

## Opting Out: `version: 1` Compatibility Mode

To smooth the upgrade, the OSS v1.5.0 release introduced a `version: 1` compatibility shim that preserves the old "empty array allows all" semantics for `config.json` only. Enterprise v1.4.0 inherits this shim.

```json theme={null}
{
  "version": 1,
  "providers": { ... }
}
```

| Value | Behavior |
| - | - |
| `2` (default) | New deny-by-default semantics: empty = deny all, `["*"]` = allow all |
| `1` | Legacy semantics: empty = allow all (auto-normalized to `["*"]` at startup) |

This shim **only applies to `config.json`**. Records created or updated through the REST API always use the new semantics. The automatic database migration that runs on startup is also unaffected.

<Warning>
  `version: 1` is a temporary compatibility shim. Plan to update your `config.json` to explicit `["*"]` wildcards and remove the `version` field before the next major Enterprise release.
</Warning>

***

## Complete Migration Checklist

<Steps>
  <Step title="Backup your database">
    Snapshot your config store database (Postgres dump or SQLite file copy) before starting the upgrade. The v1.4.0 startup migration is one-way.
  </Step>

  <Step title="Apply the OSS v1.5.0 migration steps">
    Work through the [OSS v1.5.0 Migration Guide](/migration-guides/v1.5.0) checklist: update `models`, `allowed_models`, `key_ids`, `tools_to_execute`, rename `allowed_keys` to `key_ids`, migrate `budget` to `budgets` on Virtual Keys and provider configs, ensure every VK has at least one provider config, migrate provider key management to dedicated endpoints, remove `allow_direct_keys`, migrate HTTP header-key callers to Bifrost-managed keys + virtual keys, migrate Go SDK `BifrostContextKeyDirectKey` callers to `BifrostContextKeyAPIKeyID`/`BifrostContextKeyAPIKeyName`, and update Go SDK references.
  </Step>

  <Step title="Open the gRPC cluster port (10102/TCP) on every node">
    Update Kubernetes StatefulSets/Deployments, headless Services, NetworkPolicies, and any cloud-level security groups or firewall rules to allow `10102/TCP` peer-to-peer between cluster nodes. **Helm users:** upgrade to Bifrost chart `>= 2.1.14`, which exposes this port automatically.
  </Step>

  <Step title="Verify OIDC group claims in tokens">
    Decode an SSO login token and confirm the field configured in `teamIdsField` is populated. If your IdP relied on directory API enrichment, configure the IdP to include those groups directly in the token.
  </Step>

  <Step title="Update Helm values for `key_ids`">
    Rename `allowed_keys` to `key_ids` in any Helm `virtualKeys[].provider_configs[]` entries.
  </Step>

  <Step title="Roll out one node at a time">
    v1.4.0 advertises an `ack:v1` capability for cluster ACK tracking. Older Enterprise versions are excluded from the pending-ACK set and will not trigger false retries, so a one-pod-at-a-time rolling upgrade works without quorum loss.
  </Step>

## Complete Migration Checklist (cont. 1)

  <Step title="Run a cluster diagnostic after the rollout completes">
    From the cluster topology view (or the equivalent admin endpoint), trigger a diagnostic broadcast and confirm every node ACKs. This validates that `10102/TCP` is reachable peer-to-peer end-to-end.
  </Step>
</Steps>

***
