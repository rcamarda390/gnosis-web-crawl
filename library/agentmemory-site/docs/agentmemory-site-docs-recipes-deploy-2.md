---
title: "Self-host and deploy: Fly.io"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/recipes/deploy.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Self-host and deploy: Fly.io."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-deploy.md
---

# Self-host and deploy

> Source: https://www.agent-memory.dev/docs/recipes/deploy.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Self-host and deploy: Fly.io.

## Fly.io

From the root of a checkout of the repository, create the app and its volume, then deploy with the repository's config:

```bash theme={"dark"}
fly apps create <unique-app-name>
fly volumes create agentmemory_data --region iad --size 1 --app <unique-app-name>
fly deploy --config deploy/fly/fly.toml --app <unique-app-name>
```

REST is served over HTTPS at https://<app>.fly.dev. Read the secret with:

```bash theme={"dark"}
fly ssh console --app <app> -C 'cat /data/secret'
```

The viewer is published on port 8443 behind TLS. Before you use it, set VIEWER_ALLOWED_HOSTS to <app>.fly.dev:8443,localhost:3113 and VIEWER_ALLOWED_ORIGINS to https://<app>.fly.dev:8443, then browse to https://<app>.fly.dev:8443 and enter the secret. Keep localhost:3113 in the list for Fly's internal health check. Fly volumes are regional, so use snapshots or an off-region backup. See [deploy/fly/README.md](https://github.com/rohitg00/agentmemory/blob/main/deploy/fly/README.md).

## Coolify

1. Create a Docker Compose application

In Coolify, create a Docker Compose application from rohitg00/agentmemory, with base directory . and Compose path deploy/coolify/docker-compose.yml.

2. Add the REST domain

Set the public REST domain to container port 3111. The service keeps its data on the agentmemory-data volume at /data and uses /agentmemory/livez as the health check.

3. Add the viewer domain (optional)

For browser access, add a second domain for container port 3113, enable TLS, and set VIEWER_ALLOWED_HOSTS and VIEWER_ALLOWED_ORIGINS to that exact host and https:// origin.

4. Read the secret

```bash theme={"dark"}
docker compose exec agentmemory cat /data/secret
```

docker compose down -v deletes all AgentMemory data. Back up the volume before redeploys. See [deploy/coolify/README.md](https://github.com/rohitg00/agentmemory/blob/main/deploy/coolify/README.md).

## Connect your agents

Point each agent at the deployed server with its HTTPS URL and the secret:

```bash theme={"dark"}
export AGENTMEMORY_URL=https://<your-domain>
export AGENTMEMORY_SECRET=<the server's secret>
npx -y @agentmemory/agentmemory connect
```

Hooks send captures only to a loopback address or an https:// URL. The [remote team server recipe](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-remote-team-server.md) covers sharing one server with a team.

A provider key alone turns nothing on. For LLM summaries, set AGENTMEMORY_LLM_PROVIDER and that provider's key on the server; for LLM-written observation compression, also set AGENTMEMORY_AUTO_COMPRESS=true. See [Configuration](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md).

## Agents in sandboxes

If your agents run in Docker Sandboxes, E2B, Daytona, Vercel Sandbox, Modal, Fly.io Sprites, Boat, or InstaBox, a server deployed here gives them memory that outlives each sandbox. See [Agents in sandboxes](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-sandboxes.md).

For memory that stays local to a Docker sandbox, use the [sbx/agentmemory kit](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-sandboxes.md) instead.
