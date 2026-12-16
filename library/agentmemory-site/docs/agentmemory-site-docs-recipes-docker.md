---
title: "Docker"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/recipes/docker.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Docker."
relates_to:
---

# Docker

> Source: https://www.agent-memory.dev/docs/recipes/docker.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Docker.

> Run AgentMemory from the prebuilt Docker Hub image with a persistent volume and your own secret.

Each release from 0.9.32 is published to Docker Hub as ghumarerohit/agentmemory for linux/amd64 and linux/arm64. The image runs the full stack: the engine, the workers, the REST API on 3111, and the viewer on 3113.

If your agent runs in Docker Sandboxes and you want memory inside the sandbox, use the [sbx/agentmemory kit](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-sandboxes.md) with sbx run --kit. It's a mixin, not the standalone docker run image below.

## 1. Choose a secret

Set your own secret if any client runs on another machine. Clients outside the container cannot read the generated file.

```bash theme={"dark"}
openssl rand -hex 32
```

## 2. Start the container

```bash theme={"dark"}
docker pull ghumarerohit/agentmemory:0.9.35
docker run -d --name agentmemory \
  -p 127.0.0.1:3111:3111 -p 127.0.0.1:3113:3113 \
  -v agentmemory-data:/data \
  -e AGENTMEMORY_SECRET=<your secret> \
  ghumarerohit/agentmemory:0.9.35
```

* -p 127.0.0.1:... publishes the ports on loopback only.
* -v agentmemory-data:/data keeps memories, the secret, and the worker cache in a named volume. Do not remove this volume unless you want to delete the memory.
* Leave out -e AGENTMEMORY_SECRET to use a generated secret. Read it with docker exec agentmemory cat /data/secret.
* Pass other settings with -e, for example -e EMBEDDING_PROVIDER=local. The image includes the on-device embedding packages.

The first start downloads the pinned state and http workers, so it needs network access.

## 3. Verify

```bash theme={"dark"}
curl -fsS http://localhost:3111/agentmemory/livez
```

Expect: JSON with "status":"ok". Then open http://localhost:3113 and enter the secret when the viewer asks.

## 4. Connect your agent

The agent runs on the host, not in the container. Point it at the published port:

```bash theme={"dark"}
export AGENTMEMORY_URL=http://localhost:3111
export AGENTMEMORY_SECRET=<your secret>
npx -y @agentmemory/agentmemory connect <agent>
```

For a server that other machines use, put HTTPS in front of port 3111. See [Remote team server](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-remote-team-server.md).

## Upgrade

Pin a version tag for deployments. latest follows the highest stable release. To upgrade, start a new container on the same volume:

```bash theme={"dark"}
docker pull ghumarerohit/agentmemory:<new version>
docker stop agentmemory
docker rm agentmemory
docker run -d --name agentmemory \
  -p 127.0.0.1:3111:3111 -p 127.0.0.1:3113:3113 \
  -v agentmemory-data:/data \
  -e AGENTMEMORY_SECRET=<your secret> \
  ghumarerohit/agentmemory:<new version>
```

docker rm removes the container only. The agentmemory-data volume keeps the memory.

## Build from source

To build the image yourself, or to use Docker Compose, see [Deployment](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).
