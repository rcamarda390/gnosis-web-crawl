---
title: "Deployment: Prebuilt image"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/deployment.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Deployment: Prebuilt image."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment-2.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment-4.md
---

# Deployment

> Source: https://www.agent-memory.dev/docs/deployment.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Deployment: Prebuilt image.

## Prebuilt image

Each release from 0.9.32 is also published to Docker Hub for linux/amd64 and linux/arm64, built from the same Dockerfile at the release tag:

```bash theme={"dark"}
docker pull ghumarerohit/agentmemory:0.9.35
docker run -d --name agentmemory \
  -p 127.0.0.1:3111:3111 -p 127.0.0.1:3113:3113 \
  -v agentmemory-data:/data \
  ghumarerohit/agentmemory:0.9.35
```

Keep /data on a persistent volume; it holds the memories, the generated secret (docker exec agentmemory cat /data/secret) and the worker cache. The first start fetches the pinned state and http workers, so it needs network access. Pass AGENTMEMORY_SECRET, EMBEDDING_PROVIDER and other settings with -e. latest follows the highest stable release; pin a version tag for deployments.

Fly.io, Railway, Render, and Coolify templates use the same Dockerfile; [Self-host and deploy](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-deploy.md) gives the steps for each. Follow the [deployment guide](https://github.com/rohitg00/agentmemory/blob/main/deploy/README.md) for public host/origin configuration and existing-volume migration. The old CLI Docker mode is retired: stop its container using the command printed by the CLI, back up its volume, and preserve it when starting the new deployment. Existing state_store.db data is read in place; legacy /data/.hmac credentials migrate to /data/secret. Do not run both runtimes against one volume.

## Remote and shared servers

Run the daemon on one machine and point every client at it:

```bash theme={"dark"}
# on each client machine / in each agent's env
export AGENTMEMORY_URL=https://memory.example.com
export AGENTMEMORY_SECRET=<the server's secret>
```

status, doctor, the MCP shim, and the integration plugins all honor AGENTMEMORY_URL. Rules for going beyond loopback:

* Auth is already on. When AGENTMEMORY_SECRET is unset, the server generates one into ~/.agentmemory/secret (mode 0600) on first start. The public liveness probe does not need it, but health and status do. Set your own AGENTMEMORY_SECRET on the server before exposing it: a remote client needs the same explicit value to send Authorization: Bearer <secret>.
* Only expose 3111. The REST port also serves Streamable HTTP MCP at /agentmemory/mcp and authenticated SSE at /agentmemory/viewer/events. Keep the viewer (3113) private; reach it with an SSH tunnel: ssh -L 3113:localhost:3113 user@server, then open http://localhost:3113. If a web client on another origin must send writes, add that origin to VIEWER_ALLOWED_ORIGINS or requests carrying it receive a 403.
* Put TLS in front (a reverse proxy or the platform's ingress). With AGENTMEMORY_SECRET set, the CLI, MCP REST proxy and @agentmemory/mcp, hooks, Claude Code plugin bridge, agentmemory-fs-watcher, and the OpenCode plugin refuse a non-loopback http:// URL instead of sending the bearer token in clear text; use https:// or a loopback tunnel.
* A VPN or a private mesh network such as Tailscale does not change these rules. An address on that network is not a loopback address, so clients still need an https:// URL (or a loopback tunnel) and an explicit AGENTMEMORY_SECRET.
* Sandboxed MCP clients that can't probe localhost can set AGENTMEMORY_FORCE_PROXY=1 to trust AGENTMEMORY_URL directly.

## Remote and shared servers (cont. 1)

Teammates sharing one daemon use the [team feed](by-subject/agentmemory-site/docs/agentmemory-site-docs-sharing.md); separate daemons that should exchange memories use the [mesh](by-subject/agentmemory-site/docs/agentmemory-site-docs-sharing.md).
