---
title: "agentmemory README: Windows (cont. 1)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Windows (cont. 1)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-17.md
  - by-subject/agentmemory/general/agentmemory-readme-19.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Windows (cont. 1).

## Windows (cont. 1)

<p>
  <a href="https://fly.io/launch?repo=https://github.com/rohitg00/agentmemory"><img src="https://img.shields.io/badge/Deploy%20to-fly.io-8b5cf6?style=for-the-badge&logo=fly.io&logoColor=white" alt="Deploy to fly.io" /></a>
  <a href="https://railway.com/new/template?template=https%3A%2F%2Fgithub.com%2Frohitg00%2Fagentmemory"><img src="https://img.shields.io/badge/Deploy%20to-Railway-0B0D0E?style=for-the-badge&logo=railway&logoColor=white" alt="Deploy to Railway" /></a>
</p>

Render's one-click deploy button requires render.yaml at the repository root, which we deliberately keep clean. Use the Render Blueprint flow documented in [deploy/render/](https://github.com/rohitg00/agentmemory/blob/v0.9.36/deploy/render/README.md) to point at the in-repo blueprint manually.

Full setup details (bearer authentication, viewer access, rotation and backups)
live in [deploy/](https://github.com/rohitg00/agentmemory/blob/v0.9.36/deploy/README.md):

- [deploy/fly](https://github.com/rohitg00/agentmemory/blob/v0.9.36/deploy/fly/README.md): single machine with
  auto_stop_machines = "stop" and a persistent volume.
- [deploy/railway](https://github.com/rohitg00/agentmemory/blob/v0.9.36/deploy/railway/README.md): REST service with
  a volume attached in the dashboard.
- [deploy/render](https://github.com/rohitg00/agentmemory/blob/v0.9.36/deploy/render/README.md): Blueprint flow with
  a persistent disk.
- [deploy/coolify](https://github.com/rohitg00/agentmemory/blob/v0.9.36/deploy/coolify/README.md): self-hosted on your
  own VPS via [Coolify](https://coolify.io/self-hosted); same Docker
  Compose stack, you own the host and the data.

REST uses port 3111; the viewer uses 3113. Keep both private or protect them with authentication and TLS. Platform-specific exposure settings and [legacy Docker migration](https://github.com/rohitg00/agentmemory/blob/v0.9.36/deploy/README.md#migrating-from-the-legacy-cli-docker-mode) are covered in the deployment guide.

<h2 id="why-agentmemory"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-why.svg"><img src="assets/tags/section-why.svg" alt="Why agentmemory" height="32" /></picture></h2>

Project knowledge gets scattered across chats and instruction files. AgentMemory makes past decisions, fixes and lessons searchable from the agent you are using now.

## Windows (cont. 2)

```text
Session 1: "Add auth to the API"
  Agent writes code, runs tests, fixes bugs
  Connected hooks capture supported tool events
  Observations become searchable project history

Session 2: "Now add rate limiting"
  Agent recalls:
    - Auth uses JWT middleware in src/middleware/auth.ts
    - Tests in test/auth.test.ts cover token validation
    - You chose jose over jsonwebtoken for Edge compatibility
  Continues with the earlier decisions in context.
```

## vs built-in agent memory

Agent instructions and memory files remain useful for stable project guidance. AgentMemory adds searchable session history, source-linked memories and coordination across connected agents.

| | Built-in (CLAUDE.md) | agentmemory |
|---|---|---|
| Upkeep | Manually curated instructions | Indexed session history and memories |
| Search | Loads everything into context | BM25 + vector + graph (top-K only) |
| Context budget | Depends on the files included | Configurable recall budget with source expansion |
| Cross-agent | Per-agent files | MCP + REST (any agent) |
| Coordination | Depends on the agent | Leases, signals, actions, routines |
| Observability | Read files manually | Real-time viewer on :3113 |

<h2 id="how-it-works"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-how.svg"><img src="assets/tags/section-how.svg" alt="How It Works" height="32" /></picture></h2>
