---
title: "Docker-Native Install: Persistent Docker lifecycle from the native wrapper"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/docker-install.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Docker-Native Install: Persistent Docker lifecycle from the native wrapper."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-docker-install.md
---

# Docker-Native Install

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/docker-install.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use Docker-Native Install: Persistent Docker lifecycle from the native wrapper.

## Persistent Docker lifecycle from the native wrapper

The Docker-native headroom wrapper exposes the persistent Docker lifecycle directly:

```bash
headroom install apply --profile default --preset persistent-docker
headroom install status
headroom install restart
headroom install remove
```

In Docker-native mode this surface is intentionally scoped to persistent-docker:

- supported: apply, status, start, stop, restart, remove
- supported flags: --profile, --port, --backend, --anyllm-provider, --region, --mode, --memory, --no-telemetry, --image
- not supported: persistent-service, persistent-task, or provider/user/system mutation flags such as --scope, --providers, and --target

Those broader lifecycle and config-mutation flows still belong to the Python-native headroom install ... command.

Persistent Docker deployments launched by the wrapper also tag the proxy process with deployment metadata, so /health reports the active profile, preset, runtime, supervisor, and scope the same way the Python install subsystem does.

## Docker Compose support

Use docker/docker-compose.native.yml when you want an explicit compose-managed proxy or CLI shell, or when you prefer compose over the native wrapper's headroom install ... surface.

## Persistent Docker runtime

The proxy service uses restart: unless-stopped, so compose can act as the always-on Docker runtime for Headroom:

```bash
export HEADROOM_HOST_HOME="$HOME"
export HEADROOM_WORKSPACE="$PWD"
docker compose -f docker/docker-compose.native.yml up -d proxy
```

```powershell
$env:HEADROOM_HOST_HOME = $HOME
$env:HEADROOM_WORKSPACE = (Get-Location).Path
docker compose -f docker/docker-compose.native.yml up -d proxy
```

This is a supported persistent-Docker path when you want the proxy managed explicitly through Compose instead of the installed wrapper.

HEADROOM_WORKSPACE vs HEADROOM_WORKSPACE_DIR

These are two different variables — both are set by the compose file, and both are retained for backward compatibility:

- HEADROOM_WORKSPACE (host-side) is the directory the compose file bind-mounts into the container as /workspace. It behaves like CWD in a native (non-Docker) run.
- HEADROOM_WORKSPACE_DIR (inside the container) is the canonical Headroom state root from the [filesystem contract](https://github.com/docs/filesystem-contract). The compose file sets it to /tmp/headroom-home/.headroom so the proxy resolves savings, logs, TOIN, and memory under the bind-mounted ${HOME}/.headroom.

You do not need to set HEADROOM_WORKSPACE_DIR manually when using the shipped compose file — it is already in the environment: block.

## macOS / Linux

```bash
export HEADROOM_HOST_HOME="$HOME"
export HEADROOM_WORKSPACE="$PWD"
docker compose -f docker/docker-compose.native.yml up proxy
```

## Windows PowerShell

```powershell
$env:HEADROOM_HOST_HOME = $HOME
$env:HEADROOM_WORKSPACE = (Get-Location).Path
docker compose -f docker/docker-compose.native.yml up proxy
```

You can also run one-off CLI commands through compose:

```bash
docker compose -f docker/docker-compose.native.yml run --rm cli learn
docker compose -f docker/docker-compose.native.yml run --rm cli mcp install
```

## Environment passthrough

The wrapper forwards Headroom and provider environment variables into the container, including common prefixes such as:

- HEADROOM_
- ANTHROPIC_
- OPENAI_
- GEMINI_
- AWS_
- GOOGLE_ / GOOGLE_CLOUD_
- AZURE_
- OTEL_

That keeps provider auth and runtime config working without maintaining a separate env file for the container.

## Notes

- Docker is the only required Headroom runtime dependency on the host.
- Wrapped tools like Claude Code, Codex CLI, Aider, and Cursor still run on the host when you use headroom wrap ....
- The install scripts are idempotent: rerunning them refreshes the wrapper and image without duplicating shell profile blocks.
- For persistent service and task installs, use the Python-native headroom install ... workflow — see [Persistent Installs](https://github.com/docs/persistent-installs).
- For Docker-native headroom install ..., the wrapper persists its profile manifest under ~/.headroom/deploy/<profile>/.

## Next steps

Quickstart

Proxy Server

Installation (pip / npm / plain Docker)
