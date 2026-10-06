---
title: "Persistent Installs"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/persistent-installs.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Persistent Installs."
relates_to: ["headroom-docs-content-docs-persistent-installs-2"]
---

# Persistent Installs

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/persistent-installs.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Persistent Installs.

Headroom can be installed as a durable local runtime instead of only being started ad hoc with `headroom proxy` or `headroom wrap ...`.

Use `headroom deploy` when you want the one-line path: Headroom chooses the best local runtime it can run on the current host, configures detected tools, starts the proxy at `http://127.0.0.1:8787`, and stores the deployment profile for later lifecycle commands.

Use the lower-level Python-native `headroom install` CLI when you need to force a specific service, task, Docker, scope, or provider target. Both surfaces create profiles that `wrap` can reuse or recover instead of starting a second ephemeral proxy.

## Runtime matrix

| Mode | What stays running | Primary entrypoint |
|---|---|---|
| Turnkey Deploy | Docker, scheduled watchdog, or detached runtime selected for this host | `headroom deploy` |
| Persistent Service | Native background service | `headroom install apply --preset persistent-service` |
| Persistent Task | Scheduled watchdog + on-demand runner | `headroom install apply --preset persistent-task` |
| Persistent Docker | Restartable Docker container | `headroom install apply --preset persistent-docker` |
| On-Demand CLI (Python) | Nothing after command exits | `headroom proxy` |
| On-Demand CLI (Docker) | Nothing after container exits | Docker-native wrapper / compose CLI |
| Wrapped (Python) | Proxy lasts for wrapped session | `headroom wrap ...` |
| Wrapped (Docker) | Containerized proxy + host tool session | Docker-native wrapper |

## Turnkey local deployment

```bash
headroom deploy
headroom install status
```

`deploy` prefers the most capable restartable path it can prove is available. On NVIDIA workstations with Docker GPU support, such as an RTX 4090 host with the NVIDIA container runtime installed, it uses Docker GPU passthrough. Otherwise it prefers plain Docker, then the native scheduled watchdog for the host when available (`launchd`, Task Scheduler, or cron). If no supported supervisor is present, it still starts a managed detached Python runtime instead of failing on missing platform services.

## Persistent service on the local machine

```bash
headroom install apply --preset persistent-service --providers auto
headroom install status
```

This installs a background service on the current machine, applies persistent tool wiring, and keeps the proxy healthy on port `8787`.

## Persistent watchdog task

```bash
headroom install apply --preset persistent-task --providers manual --target claude --target codex
```

This installs a scheduled recovery path instead of a traditional always-running service.

## Persistent Docker

```bash
headroom install apply --preset persistent-docker --scope user --providers auto
```

This uses Docker's restart policy instead of an OS supervisor.

If you are using the Docker-native host wrapper instead of a Python install, you can use `headroom install apply|status|start|stop|restart|remove` for the `persistent-docker` preset directly from the installed wrapper. Service/task installs and provider/user/system mutation flows still belong to the Python-native CLI.

## Rootless Podman file ownership

For the Python-native `persistent-docker` preset, if `docker` is a Podman wrapper
script rather than a symlink, set `HEADROOM_CONTAINER_RUNTIME=podman` in the
installer/runtime environment so it selects the Podman path.

On Linux the Podman command combines `--userns=keep-id` with an
explicit `--user` using the invoking user's UID and GID. Both are needed on
Podman versions that honor the image's `USER root` even with `keep-id`: the
namespace preserves the host mapping, and the process user keeps newly created
files owned by the host user. The configured image is not changed.

Restart the deployment with the updated installer to use these flags. This
prevents new ownership mismatches; it does not repair files created by an older
container. Inspect and restore ownership of affected files separately before
restarting if the host user can no longer read them.
