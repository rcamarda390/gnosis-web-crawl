---
title: "Multinode Deployment: Summary"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/how-to/multinode.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Multinode Deployment: Summary."
relates_to: ["bifrost-deployment-guides-how-to-multinode", "bifrost-deployment-guides-how-to-multinode-3"]
---

# Multinode Deployment

> Source: https://docs.getbifrost.ai/deployment-guides/how-to/multinode.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Multinode Deployment: Summary.

## Summary

| Scenario | Recommendation |
| - | - |
| Single node | Use `config_store` for UI access |
| Multinode OSS | Use shared `config.json` without `config_store` |
| Multinode Enterprise | Use P2P clustering with `config_store` |

For OSS multinode deployments, the shared `config.json` approach provides a simple, reliable way to keep all nodes in sync without the complexity of database synchronization.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
