---
title: "Recipes"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/recipes/overview.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Recipes."
relates_to:
---

# Recipes

> Source: https://www.agent-memory.dev/docs/recipes/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Recipes.

> Complete setups for common AgentMemory deployments, from a team server to fully local models.

Each recipe is a complete setup for one goal. It lists the commands, the configuration, and a check that proves it works. All recipes use AgentMemory 0.9.35.

> [card] [Remote team server](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-remote-team-server.md)
>
> One HTTPS server with a shared secret. Every teammate's agent sends memory to it.

> [card] [Fully local](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-fully-local.md)
>
> LLM features from Ollama or LM Studio and on-device embeddings. Nothing goes to a cloud provider.

> [card] [Self-host and deploy](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-deploy.md)
>
> Docker on your machine, or Railway, Render, Fly.io, and Coolify from the configs in the repository.

> [card] [Docker](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-docker.md)
>
> The prebuilt image with a persistent volume and your own secret.

> [card] [Move between machines](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-move-between-machines.md)
>
> Export memory from one server and import it into another.

## Before you start

* The default setup in the [Quickstart](by-subject/agentmemory-site/docs/agentmemory-site-docs-quickstart.md) needs no recipe. Use a recipe when you need more than one machine, local models, or a container.
* Settings go in ~/.agentmemory/.env, one NAME=value per line, without export. Restart the server after a change.
* Run npx -y @agentmemory/agentmemory doctor to see which settings the server reads.
