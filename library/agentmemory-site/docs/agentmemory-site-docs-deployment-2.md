---
title: "Deployment: Background service (cont. 2)"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/deployment.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Deployment: Background service (cont. 2)."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment-3.md
---

# Deployment

> Source: https://www.agent-memory.dev/docs/deployment.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Deployment: Background service (cont. 2).

## Background service (cont. 2)

> [tab] macOS (launchd)
>
> Write ~/Library/LaunchAgents/dev.agentmemory.compose.plist. The heredoc puts your home directory into the absolute paths that launchd requires:
>
> ```bash theme={"dark"}
> cat > ~/Library/LaunchAgents/dev.agentmemory.compose.plist <<EOF
> <?xml version="1.0" encoding="UTF-8"?>
> <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
> <plist version="1.0">
> <dict>
>   <key>Label</key><string>dev.agentmemory.compose</string>
>   <key>ProgramArguments</key>
>   <array>
>     <string>$HOME/.agentmemory/bin/iii</string>
>     <string>compose</string>
>     <string>--namespace</string>
>     <string>agentmemory-3111</string>
>     <string>--up</string>
>     <string>--file</string>
>     <string>$HOME/Library/Application Support/agentmemory/compose/worker-compose.yaml</string>
>   </array>
>   <key>EnvironmentVariables</key>
>   <dict>
>     <key>HOME</key><string>$HOME</string>
>     <key>PATH</key><string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin</string>
>     <key>III_COMPOSE_STATE_DIR</key><string>$HOME/Library/Application Support/agentmemory/compose-state</string>
>     <key>III_TELEMETRY_ENABLED</key><string>false</string>
>   </dict>
>   <key>RunAtLoad</key><true/>
>   <key>KeepAlive</key><true/>
>   <key>ThrottleInterval</key><integer>10</integer>
>   <key>ProcessType</key><string>Background</string>
>   <key>StandardOutPath</key><string>$HOME/.agentmemory/launchd-compose.log</string>
>   <key>StandardErrorPath</key><string>$HOME/.agentmemory/launchd-compose.log</string>
> </dict>
> </plist>
> EOF
> plutil -lint ~/Library/LaunchAgents/dev.agentmemory.compose.plist
> launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/dev.agentmemory.compose.plist
> ```
>
> If you loaded the older dev.agentmemory job, which ran the agentmemory CLI, remove it first with launchctl bootout gui/$(id -u)/dev.agentmemory.
>

## Background service (cont. 3)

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

The image keeps the optional on-device embedding packages, so EMBEDDING_PROVIDER=local works inside the container. REST (3111) and the viewer (3113) are published on loopback; the engine port stays internal. State, credentials, Compose cache, and logs persist on /data in the iii-data volume. The viewer asks for the bearer token, available with docker compose exec agentmemory cat /data/secret when using the generated secret. Stop with docker compose down; adding -v deletes the volume and its memories.

To enable LLM summaries in Docker, set AGENTMEMORY_LLM_PROVIDER and the corresponding key. LLM-written observation compression additionally requires AGENTMEMORY_AUTO_COMPRESS=true. The supplied Compose file forwards these settings; a provider key alone does not enable either feature.
