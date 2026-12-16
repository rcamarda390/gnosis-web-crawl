---
title: "Remote team server"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/recipes/remote-team-server.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Remote team server."
relates_to:
---

# Remote team server

> Source: https://www.agent-memory.dev/docs/recipes/remote-team-server.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Remote team server.

> Run one AgentMemory server behind HTTPS with a shared secret, and connect every teammate's agent to it.
One server holds the memory for a team. Each teammate's agent sends captures to it and recalls from it over HTTPS.
Three developers' agents send memory over HTTPS with a bearer secret to one AgentMemory server, which writes to shared state

## What you need

\* A host that runs Node.js 20 or newer, or Docker.
\* A domain name, for example memory.example.com, and a reverse proxy or platform ingress that terminates TLS.
\* A way to give the secret to each teammate, for example your password manager.

## 1. Set the secret on the server

The server generates a secret on first start, but a remote client cannot read that file. Set your own value. Generate one:
```bash theme={"dark"}
openssl rand -hex 32
```
Put it in ~/.agentmemory/.env on the server:
```env ~/.agentmemory/.env theme={"dark"}
AGENTMEMORY\_SECRET=
```
An explicit AGENTMEMORY\_SECRET always wins over the generated file.

## 2. Start the server

```bash theme={"dark"}
npm install -g @agentmemory/agentmemory
agentmemory
```
The native CLI binds the REST API to loopback. Keep it running with a service manager. See [Background service](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md). To run it in a container, use the [Docker recipe](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-docker.md).

## 3. Put HTTPS in front

Configure your reverse proxy or ingress to terminate TLS for memory.example.com and forward requests to http://127.0.0.1:3111.
\* Expose only the REST API. Do not expose the viewer on port 3113.
\* With AGENTMEMORY\_SECRET set, the CLI, MCP REST proxy and @agentmemory/mcp, hooks, Claude Code plugin bridge, agentmemory-fs-watcher, and the OpenCode capture plugin all refuse a non-loopback http:// URL instead of sending the bearer token in clear text. Use https:// or a loopback tunnel.
Check from another machine:
```bash theme={"dark"}
curl -fsS https://memory.example.com/agentmemory/livez
```
\*\*Expect:\*\* JSON with "status":"ok".

## 4. Connect each teammate

Each teammate sets two variables in the environment that starts their agent:
```bash theme={"dark"}
export AGENTMEMORY\_URL=https://memory.example.com
export AGENTMEMORY\_SECRET=
```
Then connects their agent:
```bash theme={"dark"}
npx -y @agentmemory/agentmemory connect
```
The configuration that connect writes reads AGENTMEMORY\_URL and AGENTMEMORY\_SECRET from the environment. status, doctor, the MCP server, and the hooks use the same variables.
### Agents with a plugin or native provider
Some plugins and native providers take the server URL and secret from their own settings instead of the environment. Check your agent's page in [Connectors](by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md). For example, the [Claude Code plugin](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-claude-code.md) asks for agentmemory\_url and agentmemory\_secret when you enable it, and the [Hermes provider](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-hermes.md) uses hermes memory setup.

## 5. Verify

On a teammate's machine:
```bash theme={"dark"}
npx -y @agentmemory/agentmemory status
```
\*\*Expect:\*\* Connected with the server URL and Health: ✓ healthy. For an agent with hooks, run one prompt and check that Sessions goes up.

## Open the viewer

The viewer stays on loopback on the server. Reach it through an SSH tunnel:
```bash theme={"dark"}
ssh -L 3113:localhost:3113 user@memory.example.com
```
Then open http://localhost:3113 and enter the secret when the viewer asks.

## Options

\* \*\*Per-person scope.\*\* Set TEAM\_MODE=shared, TEAM\_ID, and USER\_ID to scope memories to a team and a user, and to use the team feed. See [Sharing](by-subject/agentmemory-site/docs/agentmemory-site-docs-sharing.md).
\* \*\*Many writers.\*\* A server with several concurrent writers can use Redis for state. See [Storage backend](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).
\* \*\*Browser access from another origin.\*\* List the origin in VIEWER\_ALLOWED\_ORIGINS. Otherwise writes with that Origin header get a 403.
Read [Security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md) before you put the server on a network.
