---
title: "Deploy Bifrost: Deploy and verify"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Deploy Bifrost: Deploy and verify."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-overview.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-overview-2.md
---

# Deploy Bifrost

> Source: https://docs.getbifrost.ai/deployment-guides/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deploy Bifrost: Deploy and verify.

## Deploy and verify

The installation sequence is the same on every platform:

1. Create or select the container service or Kubernetes cluster.
2. Create the Bifrost encryption key and provider secrets.
3. For OSS with SQLite, prepare persistent /app/data storage. For PostgreSQL-only storage, including every Enterprise deployment, prepare the database connection instead.
4. Supply the image, configuration, secrets, and database connection to Bifrost.
5. Expose the Bifrost HTTP port to its intended clients.
6. Start the service and wait for /health to return 200.
7. Send one non-streaming request and one streaming request through the same endpoint your applications will use.
8. Replace or restart the container and confirm that the selected storage preserves the configuration.

```bash theme={null}
curl --fail --show-error "https://<BIFROST_HOST>/health"
# Under a path prefix (server.base_path) both spellings work through Bifrost itself; through a
# proxy that routes only the prefix, use https://<BIFROST_HOST>/<prefix>/health.
```

Before serving production traffic, complete the [deployment verification checklist](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-runtime-contract.md). For Enterprise deployments with several replicas, continue with [Cluster Mode and HA](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-cluster.md). For deployments spanning clusters or regions, see [Enterprise clustering](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md).
