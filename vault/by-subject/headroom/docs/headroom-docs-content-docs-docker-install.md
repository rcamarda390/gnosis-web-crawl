---
title: "Docker-Native Install"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/docker-install.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Docker-Native Install."
relates_to: ["headroom-docs-content-docs-docker-install-2"]
---

# Docker-Native Install

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/docker-install.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Docker-Native Install.

Run Headroom without installing Python or Node.js on the host. The install scripts add a native `headroom` wrapper that keeps **Headroom itself** in Docker while orchestrating the rest of your workflow on the host OS.

## One-line install

### Linux

```bash
curl -fsSL https://raw.githubusercontent.com/headroomlabs-ai/headroom/main/scripts/install.sh | bash
```

### macOS (bash 4.3+)

```bash
curl -fsSL https://raw.githubusercontent.com/headroomlabs-ai/headroom/main/scripts/install.sh | "$(brew --prefix bash)/bin/bash"
```

Stock `/bin/bash` on macOS is 3.2, so install a newer bash first (for example via Homebrew) and run the installer with that shell. The installed wrapper pins that same bash interpreter so later invocations stay on the supported runtime.

### Windows PowerShell

```powershell
irm https://raw.githubusercontent.com/headroomlabs-ai/headroom/main/scripts/install.ps1 | iex
```

## What the installer does

1. Verifies Docker is installed and available.
2. Pulls `ghcr.io/headroomlabs-ai/headroom:latest` by default, or reuses / pulls `HEADROOM_DOCKER_IMAGE` when you set a custom image override.
3. Installs a `headroom` wrapper into `~/.local/bin` or `~/bin`.
4. Updates shell startup files so the wrapper directory is on `PATH`.

The wrapper keeps Headroom inside Docker and mounts host state back into the container so native behavior stays consistent:

- project workspace → `/workspace`
- `~/.headroom`
- `~/.claude`
- `~/.codex`
- `~/.gemini`

Port `8787` stays the default, so `http://localhost:8787` works the same way as a native install.

Published releases also push versioned GHCR tags such as `ghcr.io/headroomlabs-ai/headroom:0.37.0`, and those images are built with the same synced package version used for the matching PyPI and npm release.

## Native Headroom commands

These run directly inside the container:

```bash
headroom proxy
headroom learn
headroom mcp install
headroom memory list
```

For `proxy`, the maintained wrapper always publishes the selected host port on
loopback. It passes `--host 0.0.0.0` inside the container so that the loopback
publication can reach the container, and it has no public-publication override.
For local-only use no token is needed, but the proxy refuses to start on a
non-loopback bind without one unless you acknowledge that the runtime already
restricts who can reach the port (here: the `127.0.0.1` publication):

```bash
docker run --rm -it \
  -p 127.0.0.1:8787:8787 \
  -e HEADROOM_ALLOW_UNAUTHENTICATED_BIND=1 \
  -v "$PWD:/workspace" \
  -w /workspace \
  ghcr.io/headroomlabs-ai/headroom:latest \
  --host 0.0.0.0 --port 8787
```

The maintained wrappers (`headroom install`, the `install.sh` / `install.ps1`
native wrappers, and `docker/docker-compose.native.yml`) set that acknowledgement
themselves, and only together with the `127.0.0.1` publication it depends on.

For deliberate public access, publish on an explicit public address and set
`HEADROOM_PROXY_TOKEN`:

```bash
docker run --rm -p 0.0.0.0:8787:8787 \
  -e HEADROOM_PROXY_TOKEN='replace-with-a-secret' \
  ghcr.io/headroomlabs-ai/headroom:latest --host 0.0.0.0 --port 8787
```

## `wrap` commands

`wrap` is host-oriented in Docker-native mode:

- the wrapper starts the Headroom proxy in Docker
- container-side prep writes Headroom config and memory into mounted host files
- the target CLI itself is launched on the host by the wrapper

Supported host wrap flows:

- `headroom wrap claude`
- `headroom wrap codex`
- `headroom wrap aider`
- `headroom wrap cursor`
- `headroom wrap openclaw`
- `headroom unwrap openclaw`

OpenClaw remains host-native in Docker-native mode:

- the host must already have the `openclaw` CLI installed
- `headroom wrap openclaw` installs/configures the Headroom plugin through the host `openclaw` CLI
- plugin auto-start still launches the installed host `headroom` wrapper from `PATH`, which then runs Headroom in Docker
- local plugin source mode (`--plugin-path`) is also supported, but it may require host `npm` when build steps are needed
