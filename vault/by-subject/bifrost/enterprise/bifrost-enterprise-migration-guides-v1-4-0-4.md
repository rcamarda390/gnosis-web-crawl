---
title: "Migrating to Enterprise v1.4.0: Troubleshooting"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/migration-guides/v1.4.0.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating to Enterprise v1.4.0: Troubleshooting."
relates_to: ["bifrost-enterprise-migration-guides-v1-4-0", "bifrost-enterprise-migration-guides-v1-4-0-3"]
---

# Migrating to Enterprise v1.4.0

> Source: https://docs.getbifrost.ai/enterprise/migration-guides/v1.4.0.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating to Enterprise v1.4.0: Troubleshooting.

## Troubleshooting

**Cluster nodes form membership but governance counters do not converge**

The gossip port (10101) is reachable but the gRPC port (10102) is blocked. Memberlist will form the cluster correctly, but application messages (counters, config sync, routing rules) will not propagate. Verify `10102/TCP` is open peer-to-peer in your NetworkPolicy / security group configuration, then trigger a cluster diagnostic to confirm.

**Users losing team assignments after upgrade**

The v1.4.0 OIDC change removed platform-wide group enrichment. Verify the SSO token from your IdP includes the field configured in `teamIdsField`. If it doesn't, update the IdP token configuration to include the relevant group claims directly.

**All requests returning 403/blocked after upgrade**

This is the OSS v1.5.0 deny-by-default behavior. A provider key has `models: []`, a Virtual Key has no `provider_configs`, or a provider config has `allowed_models: []`. See the [OSS troubleshooting section](/migration-guides/v1.5.0#troubleshooting) for full guidance.

**Helm install fails on `allowed_keys`**

Rename `allowed_keys` to `key_ids` in `virtualKeys[].provider_configs[]`. The chart no longer accepts the old field name.

**Cluster diagnostic shows some peers as "no ACK"**

Either the affected peers are still on a pre-v1.4.0 Enterprise version (they don't advertise `ack:v1`, which is expected during a rolling upgrade), or `10102/TCP` is not reachable to those peers. Check the React Flow cluster topology view for state and edge color, then verify network reachability.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
