---
title: "Persistent Installs: Windows happy path: auto-start and warm-join"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/persistent-installs.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Persistent Installs: Windows happy path: auto-start and warm-join."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-persistent-installs.md
  - by-subject/headroom/docs/headroom-docs-content-docs-persistent-installs-3.md
---

# Persistent Installs

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/persistent-installs.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Persistent Installs: Windows happy path: auto-start and warm-join.

## Windows happy path: auto-start and warm-join

```powershell
headroom install apply --preset persistent-task --providers manual --target claude --target codex
headroom install status
```

1. Auto-start. Apply registers hidden Task Scheduler tasks headroom-<profile>-startup (at boot) and headroom-<profile>-health (every 5 minutes). Whichever fires first starts the proxy, so it is already up when your first agent launches. If Windows rejects the logged-off (S4U) registration for a non-elevated account, Headroom automatically falls back to a session-scoped health task that runs every 5 minutes while you are logged on and prints a warning. No admin prompt or manual step is required.
2. Warm-join. Every later agent joins the running proxy instead of starting another one. headroom wrap claude|codex|copilot ... checks for a matching persistent deployment on the requested port, reuses it when healthy, and serializes startup per port so concurrent launches never start duplicate proxies. For task-based deployments, wrap does not itself restart a stopped proxy (it warns that the deployment cannot be auto-recovered); the startup and health tasks attempt recovery on their next eligible trigger (the health task is scheduled every 5 minutes). Point agents at the persistent port and let your launcher run headroom install agent ensure --profile <profile> first if you need the proxy guaranteed up at launch.
3. Verify. headroom install status should report Status: running and Healthy: yes, and curl http://127.0.0.1:<port>/health should return JSON with "status": "healthy" and "ready": true. Launch each agent and confirm it appears in the proxy log (client=claude, client=codex, ...).

After the one-time apply, no further user interaction is needed.

## Persistent Docker

```bash
headroom install apply --preset persistent-docker --scope user --providers auto
```

This uses Docker's restart policy instead of an OS supervisor.

If you are using the Docker-native host wrapper instead of a Python install, you can use headroom install apply|status|start|stop|restart|remove for the persistent-docker preset directly from the installed wrapper. Service/task installs and provider/user/system mutation flows still belong to the Python-native CLI.

## Rootless Podman file ownership

For the Python-native persistent-docker preset, if docker is a Podman wrapper
script rather than a symlink, set HEADROOM_CONTAINER_RUNTIME=podman in the
installer/runtime environment so it selects the Podman path.

On Linux the Podman command combines --userns=keep-id with an
explicit --user using the invoking user's UID and GID. Both are needed on
Podman versions that honor the image's USER root even with keep-id: the
namespace preserves the host mapping, and the process user keeps newly created
files owned by the host user. The configured image is not changed.

Restart the deployment with the updated installer to use these flags. This
prevents new ownership mismatches; it does not repair files created by an older
container. Inspect and restore ownership of affected files separately before
restarting if the host user can no longer read them.

## Command surface

```text
headroom install apply
headroom install status
headroom install start
headroom install stop
headroom install restart
headroom install remove
```

apply creates or updates a named deployment profile, stores its manifest under ~/.headroom/deploy/<profile>/manifest.json, applies reversible configuration changes, and starts the selected runtime.

status distinguishes the default backend from the Anthropic and OpenAI protocol targets. When the health response includes a target's configuration, that target is shown as configured or default. If configuration is unavailable or omits a target, that target is shown as unknown; this does not mean it is unset. For example, a Docker bridge peer may not pass the loopback health-config gate. Target URLs and credentials are not printed. An OpenAI-compatible deployment can therefore have Default backend: anthropic and OpenAI target: configured at the same time.
