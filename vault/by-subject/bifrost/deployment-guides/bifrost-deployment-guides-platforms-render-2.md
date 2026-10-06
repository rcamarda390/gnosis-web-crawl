---
title: "Render: One-click status"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/platforms/render.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Render: One-click status."
relates_to: ["bifrost-deployment-guides-platforms-render"]
---

# Render

> Source: https://docs.getbifrost.ai/deployment-guides/platforms/render.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Render: One-click status.

## One-click status

Render supports a **Deploy to Render** button backed by a root `render.yaml`. Bifrost does not publish that Blueprint yet. A safe Blueprint must pin a tested Bifrost image and provide a reviewed configuration/secret flow; it would then need an automated update and smoke test for every Bifrost release. This guide therefore does not link to an unverified button.

## SQLite storage alternative (OSS only)

This alternative is available only for OSS Bifrost. For a single-instance SQLite deployment, create `config.json` from the [SQLite configuration](/deployment-guides/runtime-contract#sqlite), encode it as shown in Step 1, and keep the same Docker command. Remove the PostgreSQL environment variables, attach a paid persistent disk at `/app/data`, and keep one instance.

Verify that the disk is writable by container UID `1000` before storing customer configuration. A Render disk is attached to one service instance and prevents zero-downtime replacement. Enterprise deployments must use PostgreSQL 16 or later instead.

## External access

Render's web-service URL and managed TLS are one optional frontend implementation. A private service plus an external gateway is also valid. The frontend must meet the shared HTTP, health, SSE, WebSocket, timeout, and forwarded-header contract.

## Scaling and upgrades

* OSS persistent-disk SQLite: one instance and a brief interruption during replacement.
* PostgreSQL-backed OSS configuration: one instance.
* File-only OSS: several instances only with identical immutable configuration and no shared SQLite.
* Enterprise: do not claim mesh support until peer networking and the exact Enterprise release are qualified; broker mode is an advanced alternative to evaluate.

For updates, deploy an immutable tag/digest and retain it in the registry for rollback. Image-backed services do not redeploy automatically merely because a tag's digest changes. Follow the [upgrade guidance](/deployment-guides/runtime-contract#upgrade-bifrost).

## Troubleshooting

* Port not detected: set both `APP_PORT=10000` and `PORT=10000`.
* Disk deployment exits: verify `/app/data` ownership/write access for UID `1000`.
* Configuration disappears: no persistent disk was attached and stores remained local.
* No zero-downtime rollout: this is a documented Render disk limitation, not a Bifrost health-check failure.
* `/health` `503`: inspect configured store connectivity, not only process state.

Domains, managed TLS, private networking, Render Postgres, disk snapshots, alerts, and log integrations are optional platform/production features. Complete the [deployment verification checklist](/deployment-guides/runtime-contract#verify-the-deployment) and see [Enterprise clustering](/enterprise/clustering) for multinode designs.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
