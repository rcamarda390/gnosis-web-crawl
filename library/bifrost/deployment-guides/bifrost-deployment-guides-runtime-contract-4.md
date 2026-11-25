---
title: "Bifrost Deployment Requirements: Replicas and scaling"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/runtime-contract.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Bifrost Deployment Requirements: Replicas and scaling."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-runtime-contract.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-runtime-contract-3.md
---

# Bifrost Deployment Requirements

> Source: https://docs.getbifrost.ai/deployment-guides/runtime-contract.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Bifrost Deployment Requirements: Replicas and scaling.

## Replicas and scaling

| Deployment | Replica behavior |
| - | - |
| OSS with SQLite | Run one Bifrost process for the database and persistent directory |
| OSS with file-only config.json | Run several replicas with the same immutable file and secrets; restart all replicas after a configuration change |
| OSS with PostgreSQL configuration | Run one replica because live in-memory changes are not synchronized between OSS processes |
| Enterprise mesh | Run several replicas with PostgreSQL, peer discovery, 10101/TCP+UDP, and 10102/TCP |
| Enterprise broker | Run gateway replicas that connect to the Enterprise broker endpoint |

Session affinity is unnecessary for ordinary inference requests. A load balancer can distribute HTTP traffic across correctly configured replicas.

Use [Cluster Mode and HA](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-cluster.md) for an Enterprise Kubernetes cluster. See [Enterprise clustering](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md) before placing one logical Enterprise cluster across several environments.

## Verify the deployment

1. Confirm that the container remains running and logs successfully started bifrost.
2. Call /health and confirm that it returns HTTP 200.
3. When using PostgreSQL, check the startup logs for completed migrations and initialized config and log stores.
4. Send one non-streaming inference request with a configured provider.
5. Send one streaming inference request and confirm that chunks arrive incrementally through the public endpoint.
6. Restart or replace the container and confirm that configuration survives.
7. For several Enterprise replicas, confirm that every expected node appears in cluster status.

```bash theme={null}
curl --fail --show-error "https://<BIFROST_HOST>/health"

curl --fail --show-error --no-buffer \
  "https://<BIFROST_HOST>/v1/chat/completions" \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer <BIFROST_CREDENTIAL>' \
  --data '{"model":"<PROVIDER>/<MODEL>","stream":true,"messages":[{"role":"user","content":"Reply in three chunks"}]}'
```

## Upgrade Bifrost

Keep the current image version, database backup, and encryption key before an upgrade. Review the [open-source changelogs](https://docs.getbifrost.ai/changelogs/v1.6.7.md) or [Enterprise changelogs](https://docs.getbifrost.ai/changelogs/ent-v2.0.0-prerelease2.md) for the target release, deploy one version at a time, wait for /health, and test a real inference request before completing the rollout.

Bifrost runs database migrations during startup. Rolling the container image back does not reverse those migrations. Follow the release-specific migration guidance before using an older binary with newer data.
