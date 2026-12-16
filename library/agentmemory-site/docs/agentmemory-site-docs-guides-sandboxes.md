---
title: "Agents in sandboxes"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/guides/sandboxes.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Agents in sandboxes."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-sandboxes-2.md
---

# Agents in sandboxes

> Source: https://www.agent-memory.dev/docs/guides/sandboxes.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agents in sandboxes.

> Give coding agents that run in Docker Sandboxes, E2B, Daytona, Vercel Sandbox, Modal, Fly.io Sprites, Boat, or InstaBox a memory that outlives each sandbox.

Run AgentMemory inside a sandbox to keep memory across restarts, or use a separate server to keep memory after the sandbox is removed.

Docker Sandboxes
E2B
Daytona
Vercel Sandbox
Modal
Fly.io Sprites
Boat
InstaBox

## Choose where the server runs

> [tab] One server outside the sandboxes
>
> Run one AgentMemory server outside the sandboxes, and let every sandboxed agent reach it over HTTPS. Memory lives on the server, so it outlives every sandbox and is shared across runs and agents. This is the simpler setup for most teams.
>
> Deploy the server with [Self-host and deploy](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-deploy.md), or put HTTPS in front of a server you already run, as in the [remote team server recipe](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-remote-team-server.md). Set your own AGENTMEMORY_SECRET on the server.
>
> The server URL must use https://. Clients send AGENTMEMORY_SECRET only to an https:// URL or a loopback address (localhost, 127.0.0.1, ::1), and refuse plain HTTP to anything else. Inside a sandbox, an address that points at the host machine, such as host.docker.internal, is not a loopback address, so a plain http:// server on your machine does not work.

> [tab] A server inside the sandbox
>
> Run AgentMemory inside the sandbox and keep its data on storage that outlives the sandbox. This keeps memory private to that sandbox's lineage, but it needs a platform with persistent storage and network access on the first start.
>
> Point the data directory at the persistent path before you start the server:
>
> ```bash theme={"dark"}
> export AGENTMEMORY_DATA_DIR=/path/on/the/persistent/volume
> npx -y @agentmemory/agentmemory
> ```
>
> The server needs Node.js 20 or newer. The first start downloads the runtime and its workers, so the sandbox needs outbound network access then. The agent in the same sandbox reaches the server on http://localhost:3111, which is a loopback address.

## Connect the agent inside the sandbox

If you're using the AgentMemory kit for Docker Sandboxes, skip these manual steps for Claude Code and Codex. The kit registers its own MCP server.

Pass the server URL and the secret to the sandbox as environment variables, then connect the agent from inside it:

```bash theme={"dark"}
export AGENTMEMORY_URL=https://memory.example.com
export AGENTMEMORY_SECRET=<the server's secret>
npx -y @agentmemory/agentmemory connect <agent>
```

connect writes configuration that reads AGENTMEMORY_URL and AGENTMEMORY_SECRET from the environment. For an MCP client that you configure yourself, start the MCP server with npx -y @agentmemory/mcp and give it the same two variables. See [Other MCP clients](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-other-mcp-clients.md).

A sandbox needs Node.js 20 or newer to run npx. Use a separate server secret for sandboxed agents if you can: code in the sandbox can read its environment variables.

## Docker Sandboxes

[Docker Sandboxes](https://docs.docker.com/ai/sandboxes/) run agents in microVMs that you manage with the sbx CLI.
