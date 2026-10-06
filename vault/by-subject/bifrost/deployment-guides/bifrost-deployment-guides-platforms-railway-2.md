---
title: "Railway: SQLite storage alternative (OSS only)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/platforms/railway.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Railway: SQLite storage alternative (OSS only)."
relates_to: ["bifrost-deployment-guides-platforms-railway"]
---

# Railway

> Source: https://docs.getbifrost.ai/deployment-guides/platforms/railway.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Railway: SQLite storage alternative (OSS only).

## SQLite storage alternative (OSS only)

This alternative is available only for OSS Bifrost. For a single-instance SQLite deployment, create `config.json` from the [SQLite configuration](/deployment-guides/runtime-contract#sqlite), encode and inject it using Step 3, remove the PostgreSQL variables, and attach a Railway volume at `/app/data`.

Before using the deployment, confirm that the mounted path is writable by container UID `1000`. Railway volumes can be root-owned; if the platform configuration cannot provide safe write access, use PostgreSQL instead. Keep one replica because SQLite files are not a replica-coordination mechanism.

## Scaling and upgrades

* OSS SQLite volume: one replica.
* PostgreSQL-backed OSS configuration: one replica.
* File-only OSS: multiple replicas only with identical immutable config and secrets.
* Enterprise mesh: not qualified on this page; validate required peer networking or use release-qualified broker mode.

Set `RAILWAY_DEPLOYMENT_DRAINING_SECONDS` to give Bifrost time after `SIGTERM`; the platform default is not a Bifrost guarantee. Pin versioned images and use Railway deployment history or the prior tag for rollback. Database migrations are not reversed automatically.

## Troubleshooting

* `service unavailable`: verify `PORT`, `APP_PORT`, target port, and `APP_HOST` are aligned.
* Health timeout: inspect startup migration/database logs and adjust the deployment health timeout only after correcting connectivity.
* `/app/data` permission error: the root-owned Railway volume is not writable by UID `1000`; use a safe ownership mechanism or PostgreSQL.
* Configuration disappears: the deployment used ephemeral local storage.
* Stream terminates during deploy: configure sufficient draining overlap and client retry behavior.

See [Bifrost Deployment Requirements](/deployment-guides/runtime-contract), its [deployment verification checklist](/deployment-guides/runtime-contract#verify-the-deployment), and [Enterprise clustering](/enterprise/clustering) for the remaining operational guidance.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
