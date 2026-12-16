---
title: "Deployment"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/deployment.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Deployment."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment-2.md
---

# Deployment

> Source: https://www.agent-memory.dev/docs/deployment.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Deployment.

> Background services, Docker, remote servers, Windows, and clean removal

The default mode is a foreground process on your machine: npx @agentmemory/agentmemory starts the engine, the worker, the REST API on 3111, and the viewer on 3113. This page covers everything beyond that: keeping it running after you close the terminal, hosting it on another machine, and removing it cleanly.

For services, install globally first so the binary has a stable absolute path:

```bash theme={"dark"}
npm install -g @agentmemory/agentmemory
which agentmemory
```

## npm, pnpm, and Homebrew

agentmemory is published on npm as @agentmemory/agentmemory. The documented ways to run it are npx and a global npm install -g. The Docker image is the other supported channel.

* Homebrew. The project does not publish a Homebrew formula, so brew install agentmemory does not work. Node.js from Homebrew is fine: install Node.js with brew install node, then use the npm commands. The launchd example below already has /opt/homebrew/bin in its PATH. If you installed the iii engine with Homebrew, agentmemory leaves it as it is and uses its own copy in ~/.agentmemory/bin; see [Doctor checks](by-subject/agentmemory-site/docs/agentmemory-site-docs-doctor.md).
* pnpm, Yarn, and Bun. The project tests the npm and npx commands only. The configs that agentmemory connect writes start the MCP server with npx, so npx must be on the PATH of your agent in any case.

To start agentmemory automatically at login or at boot, use a background service.

## Background service

agentmemory starts the engine and workers as a detached Worker Compose daemon and then exits. A service manager cannot supervise the CLI, because the CLI is not the long-running process. Point the service manager at the iii compose daemon instead.

First, run agentmemory once. It writes the Compose project file with your ports, worker versions, and ~/.agentmemory/.env values. While it runs, copy the daemon command line, then stop it so the service manager can own the ports:

```bash theme={"dark"}
agentmemory
ps -axo command= | grep '[i]ii compose --namespace'
agentmemory stop
```

The service must run that same command. The examples below use the default REST port 3111 and the default data directory. If you use --port, --instance, or AGENTMEMORY_DATA_DIR, use the namespace and file path that ps printed.

> [!WARNING]
>
> The Compose file pins worker versions and copies .env values when agentmemory writes it. After you [upgrade agentmemory](by-subject/agentmemory-site/docs/agentmemory-site-docs-upgrade.md) or edit ~/.agentmemory/.env, stop the service, run agentmemory and agentmemory stop again, then start the service.

## Background service (cont. 1)

> [tab] Linux (systemd)
>
> Create ~/.config/systemd/user/agentmemory.service:
>
> ```ini theme={"dark"}
> [Unit]
> Description=agentmemory (iii Worker Compose)
> After=network.target
>
> [Service]
> ExecStart=%h/.agentmemory/bin/iii compose --namespace agentmemory-3111 --up --file %h/.local/share/agentmemory/compose/worker-compose.yaml
> Environment=III_COMPOSE_STATE_DIR=%h/.local/share/agentmemory/compose-state
> Environment=III_TELEMETRY_ENABLED=false
> Environment=MALLOC_ARENA_MAX=2
> Restart=on-failure
> RestartSec=10
>
> [Install]
> WantedBy=default.target
> ```
>
> ```bash theme={"dark"}
> systemctl --user daemon-reload
> systemctl --user enable --now agentmemory
> loginctl enable-linger $USER
> ```
>
> enable-linger keeps the user service alive after logout. If XDG_DATA_HOME is set, the data directory is $XDG_DATA_HOME/agentmemory instead of ~/.local/share/agentmemory.
>
> Unload with systemctl --user disable --now agentmemory.
