---
title: "Agents in sandboxes: Use the AgentMemory kit"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/guides/sandboxes.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Agents in sandboxes: Use the AgentMemory kit."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-sandboxes.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-sandboxes-3.md
---

# Agents in sandboxes

> Source: https://www.agent-memory.dev/docs/guides/sandboxes.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agents in sandboxes: Use the AgentMemory kit.

## Use the AgentMemory kit

The [sbx/agentmemory image on Docker Hub](https://hub.docker.com/r/sbx/agentmemory) is an experimental Sandbox Kit v3 mixin for Linux amd64 and arm64. Use sbx v0.45 or later. From your project directory, run the command for your agent:
```bash Claude Code theme={"dark"}
sbx run claude --kit docker.io/sbx/agentmemory:latest .
```
```bash Codex theme={"dark"}
sbx run codex --kit docker.io/sbx/agentmemory:latest .
```
If sbx run reuses an existing sandbox, it keeps that sandbox's original kit configuration. To add AgentMemory for the same project, run the command with a new name, for example sbx run claude --name agentmemory-demo --kit docker.io/sbx/agentmemory:latest .. The new sandbox doesn't inherit the old sandbox's changes or kit volume data. See [Change a sandbox's mixins](https://docs.docker.com/ai/sandboxes/customize/use-kits/#change-a-sandboxs-mixins).
Replace :latest with :0.9.35 to pin the published release. The kit bundles Node.js and the AgentMemory runtime. It starts the local service and registers a stdio MCP server named agentmemory-sbx for Claude Code and Codex. AgentMemory needs no model API key or sandbox network access: keyword search and explicit saves work locally. LLM summaries, vector embeddings, and automatic capture hooks are off.
The REST API (127.0.0.1:3111), viewer (127.0.0.1:3113), and engine (127.0.0.1:49134) listen on loopback inside the sandbox; the kit publishes no ports. Memory is shared by processes inside that sandbox, not with the host or other sandboxes.
State is stored in /home/agent/.local/share/agentmemory-sbx/data. Wait a few seconds after saving before stopping: the state worker writes to disk every two seconds. Memory on disk survives a stop and restart, but removing the sandbox removes its memory. Export anything you want to keep before removing it.

## Use the AgentMemory kit (cont. 1)

See the [upstream kit README](https://github.com/docker/sbx-kits-contrib/blob/b49bf11a00960a5659b2d82835be2090453d0f23/agentmemory/README.md) for other MCP clients and troubleshooting.

## Run without the AgentMemory kit

\* \*\*Node.js.\*\* The built-in agents use Debian-based kits. Add tools with mixins or a custom workload image built FROM a base image. See [Customize sandboxes](https://docs.docker.com/ai/sandboxes/customize/).
\* \*\*Network.\*\* All outbound traffic is blocked until a rule allows it. Allow your memory server's host with sbx policy allow network memory.example.com. See [Network rules](https://docs.docker.com/ai/governance/local/network-rules/).
\* \*\*Persistence.\*\* Files in a sandbox survive stops and restarts and are deleted when you remove the sandbox. Persistent kit volumes survive sandbox removal. See [Using sandboxes](https://docs.docker.com/ai/sandboxes/usage/) and [Use kits](https://docs.docker.com/ai/sandboxes/customize/use-kits/).

## E2B

\* \*\*Node.js.\*\* The base template includes Node.js. For a specific version, build a custom template from a Node image. See [Base image](https://docs.e2b.dev/template/base-image).
\* \*\*Network.\*\* Sandboxes have outbound internet access by default. To restrict it, allow your memory server's domain in allowOut and deny everything else in denyOut. See [Internet access](https://docs.e2b.dev/network/internet-access).
\* \*\*Environment.\*\* Pass AGENTMEMORY\_URL and AGENTMEMORY\_SECRET with the envs option of Sandbox.create. E2B notes that any code in the sandbox can read them. See [Environment variables](https://docs.e2b.dev/sandbox/environment-variables).
\* \*\*Persistence.\*\* A paused sandbox keeps its filesystem and memory. Volumes, which outlive a sandbox, are in private beta. See [Persistence](https://docs.e2b.dev/sandbox/persistence) and [Volumes](https://docs.e2b.dev/volumes).
