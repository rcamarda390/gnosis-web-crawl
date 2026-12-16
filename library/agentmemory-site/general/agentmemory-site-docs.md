---
title: "AgentMemory"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/index.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-docs-2.md
---

# AgentMemory

> Source: https://www.agent-memory.dev/docs/index.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory.

> Keep project decisions, debugging lessons, and useful context across coding sessions.

AgentMemory docs

## Memory for coding agents, kept across every session.

AgentMemory is a local memory server for coding agents. It records what your agent does, keeps the decisions and lessons that matter, and gives them back in the next session.

[Start the quickstart](by-subject/agentmemory-site/docs/agentmemory-site-docs-quickstart.md)
[Connect your agent](by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md)

Node.js 20 or newer. No model key needed. Data stays on your machine by default.

```bash npx theme={"dark"}
# Start the server: REST API on port 3111, viewer on port 3113
npx -y @agentmemory/agentmemory

# In another terminal, connect your agent and restart it
npx -y @agentmemory/agentmemory connect
```

```bash Docker theme={"dark"}
docker run -d --name agentmemory \
  -p 127.0.0.1:3111:3111 -p 127.0.0.1:3113:3113 \
  -v agentmemory-data:/data \
  ghumarerohit/agentmemory:0.9.35

# The agent runs on the host: give it the container's generated secret
export AGENTMEMORY_URL=http://localhost:3111
export AGENTMEMORY_SECRET="$(docker exec agentmemory cat /data/secret)"
npx -y @agentmemory/agentmemory connect
```

```bash global install theme={"dark"}
# Install and start the server
npm install -g @agentmemory/agentmemory
agentmemory

# In another terminal, connect your agent and restart it
agentmemory connect
```

```bash Docker Sandboxes theme={"dark"}
# Choose the command for your agent
# If the project's sandbox already exists, add --name <new-name> after the agent
sbx run claude --kit docker.io/sbx/agentmemory:latest .
sbx run codex --kit docker.io/sbx/agentmemory:latest .
```

Start here

## Choose your path

Quickstart
Start the server, connect one agent, and check that it saves and recalls a decision.

[Open](by-subject/agentmemory-site/docs/agentmemory-site-docs-quickstart.md)

Connect your agent
Plugins, hooks, and MCP for 20 coding agents and any MCP client.

[Open](by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md)

Build on the REST API
Save, search, and export memory from your own code over HTTP on port 3111.

[Open](by-subject/agentmemory-site/docs/agentmemory-site-docs-rest-api.md)

Self-host and deploy
Docker on your machine, or Railway, Render, Fly.io, and Coolify from the configs in the repo.

[Open](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-deploy.md)

For AI agents
