---
title: "Persistent Installs"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/persistent-installs.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Persistent Installs."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-persistent-installs-2.md
---

# Persistent Installs

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/persistent-installs.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Persistent Installs.

Headroom can be installed as a durable local runtime instead of only being started ad hoc with headroom proxy or headroom wrap ....

Use headroom deploy when you want the one-line path: Headroom chooses the best local runtime it can run on the current host, configures detected tools, starts the proxy at http://127.0.0.1:8787, and stores the deployment profile for later lifecycle commands.

Use the lower-level Python-native headroom install CLI when you need to force a specific service, task, Docker, scope, or provider target. Both surfaces create profiles that wrap can reuse or recover instead of starting a second ephemeral proxy.

## Runtime matrix

| Mode | What stays running | Primary entrypoint |
|---|---|---|
| Turnkey Deploy | Docker, scheduled watchdog, or detached runtime selected for this host | headroom deploy |
| Persistent Service | Native background service | headroom install apply --preset persistent-service |
| Persistent Task | Scheduled watchdog + on-demand runner | headroom install apply --preset persistent-task |
| Persistent Docker | Restartable Docker container | headroom install apply --preset persistent-docker |
| On-Demand CLI (Python) | Nothing after command exits | headroom proxy |
| On-Demand CLI (Docker) | Nothing after container exits | Docker-native wrapper / compose CLI |
| Wrapped (Python) | Proxy lasts for wrapped session | headroom wrap ... |
| Wrapped (Docker) | Containerized proxy + host tool session | Docker-native wrapper |

## Turnkey local deployment

```bash
headroom deploy
headroom install status
```

deploy prefers the most capable restartable path it can prove is available. On NVIDIA workstations with Docker GPU support, such as an RTX 4090 host with the NVIDIA container runtime installed, it uses Docker GPU passthrough. Otherwise it prefers plain Docker, then the native scheduled watchdog for the host when available (launchd, Task Scheduler, or cron). If no supported supervisor is present, it still starts a managed detached Python runtime instead of failing on missing platform services.

## Persistent service on the local machine

```bash
headroom install apply --preset persistent-service --providers auto
headroom install status
```

This installs a background service on the current machine, applies persistent tool wiring, and keeps the proxy healthy on port 8787.

## Persistent watchdog task

```bash
headroom install apply --preset persistent-task --providers manual --target claude --target codex
```

This installs a scheduled recovery path instead of a traditional always-running service.
