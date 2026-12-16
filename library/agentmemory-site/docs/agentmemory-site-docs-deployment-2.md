---
title: "Deployment: Background service (cont. 1)"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/deployment.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Deployment: Background service (cont. 1)."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment-3.md
---

# Deployment

> Source: https://www.agent-memory.dev/docs/deployment.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Deployment: Background service (cont. 1).

## Background service (cont. 1)

> enable-linger keeps the user service alive after logout. If XDG\_DATA\_HOME is set, the data directory is $XDG\_DATA\_HOME/agentmemory instead of ~/.local/share/agentmemory.
>
> Unload with systemctl --user disable --now agentmemory.
> [tab] macOS (launchd)
>
> Write ~/Library/LaunchAgents/dev.agentmemory.compose.plist. The heredoc puts your home directory into the absolute paths that launchd requires:
>
> ```bash theme={"dark"}
> cat > ~/Library/LaunchAgents/dev.agentmemory.compose.plist < xml version="1.0" encoding="UTF-8"?
>
>
>
> Labeldev.agentmemory.compose
> ProgramArguments
>
> $HOME/.agentmemory/bin/iii
> compose
> --namespace
> agentmemory-3111
> --up
> --file
> $HOME/Library/Application Support/agentmemory/compose/worker-compose.yaml
>
> EnvironmentVariables
>
> HOME$HOME
> PATH/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin
> III\_COMPOSE\_STATE\_DIR$HOME/Library/Application Support/agentmemory/compose-state
> III\_TELEMETRY\_ENABLEDfalse
>
> RunAtLoad
> KeepAlive
> ThrottleInterval10
> ProcessTypeBackground
> StandardOutPath$HOME/.agentmemory/launchd-compose.log
> StandardErrorPath$HOME/.agentmemory/launchd-compose.log
>
>
> EOF
> plutil -lint ~/Library/LaunchAgents/dev.agentmemory.compose.plist
> launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/dev.agentmemory.compose.plist
> ```
>
> If you loaded the older dev.agentmemory job, which ran the agentmemory CLI, remove it first with launchctl bootout gui/$(id -u)/dev.agentmemory.
>
> The engine log is ~/.agentmemory/launchd-compose.log. Unload with launchctl bootout gui/$(id -u)/dev.agentmemory.compose.
Check the service with agentmemory status and curl -s http://127.0.0.1:3111/agentmemory/livez.
> [!NOTE]
>
> Only run one starter. While a service manager owns the daemon, do not run agentmemory by hand: the ports are in use and the second start is refused. agentmemory stop stops the workers, and the service manager then starts them again. To stop agentmemory, stop the service.

## Docker

For memory inside Docker Sandboxes, use the separate [sbx/agentmemory kit](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-sandboxes.md). The Docker and Compose instructions below run AgentMemory as a standalone service.
Docker runs the whole stack through Worker Compose using the shared [deploy/Dockerfile](https://github.com/rohitg00/agentmemory/blob/main/deploy/Dockerfile). It builds AgentMemory from the checked-out source and pins iii 0.25.1, state@0.22.22, and http@0.22.8. Choose the application version by checking out its release tag or commit before building.
From that checkout:
```bash theme={"dark"}
docker compose up --build -d
```
The image keeps the optional on-device embedding packages, so EMBEDDING\_PROVIDER=local works inside the container. REST (3111) and the viewer (3113) are published on loopback; the engine port stays internal. State, credentials, Compose cache, and logs persist on /data in the iii-data volume. The viewer asks for the bearer token, available with docker compose exec agentmemory cat /data/secret when using the generated secret. Stop with docker compose down; adding -v deletes the volume and its memories.
To enable LLM summaries in Docker, set AGENTMEMORY\_LLM\_PROVIDER and the corresponding key. LLM-written observation compression additionally requires AGENTMEMORY\_AUTO\_COMPRESS=true. The supplied Compose file forwards these settings; a provider key alone does not enable either feature.
