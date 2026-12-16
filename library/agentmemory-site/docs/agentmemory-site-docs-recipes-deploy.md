---
title: "Self-host and deploy"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/recipes/deploy.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Self-host and deploy."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-deploy-2.md
---

# Self-host and deploy

> Source: https://www.agent-memory.dev/docs/recipes/deploy.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Self-host and deploy.

> Run AgentMemory with Docker on your own machine, or deploy it to Railway, Render, Fly.io, or Coolify from the configs in the repository.
Every option builds the same [deploy/Dockerfile](https://github.com/rohitg00/agentmemory/blob/main/deploy/Dockerfile) and runs the iii 0.25.1 Worker Compose runtime. They all keep the same three things in mind:
\* \*\*Data lives on /data.\*\* Memories, the generated secret, and the worker cache are on that volume. Keep it attached on every redeploy and back it up before upgrades.
\* \*\*Port 3111 is the REST API.\*\* It also serves MCP over Streamable HTTP at /agentmemory/mcp. The health check is /agentmemory/livez. Every other route needs the bearer secret.
\* \*\*Port 3113 is the viewer.\*\* Keep it private, or put it behind TLS with VIEWER\_ALLOWED\_HOSTS and VIEWER\_ALLOWED\_ORIGINS set to the exact host and origin. Never expose the engine port 49134.
Docker
Railway
Render
Fly.io
Coolify
> [!NOTE]
>
> There are no one-click buttons on this page. Railway's button needs a published template, and Render's button reads only a render.yaml at the repository root. AgentMemory keeps its platform configs under deploy/, so each platform takes a few setup steps that point at those files.
A platform builds the branch you connect, usually main. To deploy a specific release, connect its tag or a fork pinned to it.

## Docker

Run the prebuilt image from Docker Hub, built for linux/amd64 and linux/arm64:
```bash theme={"dark"}
docker run -d --name agentmemory \
-p 127.0.0.1:3111:3111 -p 127.0.0.1:3113:3113 \
-v agentmemory-data:/data \
ghumarerohit/agentmemory:0.9.35
```
Read the generated secret with docker exec agentmemory cat /data/secret. To build from source instead, run docker compose up --build -d from a checkout of the repository. The [Docker recipe](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-docker.md) covers the secret, settings, upgrades, and connecting your agent.

## Railway

\*\*1. Create the service from the repository\*\*
In Railway, create a service from the GitHub repository rohitg00/agentmemory or your fork. Leave the root directory at the repository root: the Dockerfile needs the root package.json and source files in its build context.
\*\*2. Point it at the config file\*\*
In the service settings, set the Config-as-Code path to /deploy/railway/railway.json. The config selects deploy/Dockerfile, runs one replica, and uses /agentmemory/livez as the health check.
\*\*3. Add a volume at /data\*\*
Add a persistent volume mounted at /data before you start the service. The config requires that mount path.
\*\*4. Deploy and read the secret\*\*
Deploy. Railway's generated HTTP domain serves the REST API on port 3111. Read the secret and send it as Authorization: Bearer :
```bash theme={"dark"}
railway ssh --service agentmemory -- 'cat /data/secret'
```
Keep the viewer (3113) private unless a TLS-terminating proxy sits in front of it. Do not expose it through a raw TCP proxy. Railway volumes do not give you a portable backup, so back up /data yourself. See [deploy/railway/README.md](https://github.com/rohitg00/agentmemory/blob/main/deploy/railway/README.md).

## Render

\*\*1. Create a Blueprint\*\*
In Render, create a Blueprint from the repository rohitg00/agentmemory or your fork. Set \*\*Blueprint Path\*\* to deploy/render/render.yaml.
\*\*2. Review the service\*\*
The Blueprint creates one Docker web service named agentmemory on the Starter plan. It has a 1 GB persistent disk at /data, uses /agentmemory/livez as the health check, and serves REST on port 3111. Auto-deploy is off. Render Free does not support persistent disks.
\*\*3. Read the secret\*\*
Open a shell on the service over SSH and run cat /data/secret. Send it as Authorization: Bearer .
Render exposes only the primary HTTP port, so reach the viewer through an SSH tunnel or a separately configured TLS proxy. Keep the disk attached on every deploy. See [deploy/render/README.md](https://github.com/rohitg00/agentmemory/blob/main/deploy/render/README.md).
