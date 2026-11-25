---
title: "Persistent Installs: Health and wrap behavior"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/persistent-installs.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Persistent Installs: Health and wrap behavior."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-persistent-installs.md
  - by-subject/headroom/docs/headroom-docs-content-docs-persistent-installs-3.md
---

# Persistent Installs

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/persistent-installs.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Persistent Installs: Health and wrap behavior.

## Health and wrap behavior

Persistent deployments publish the same readyz and health endpoints as ad hoc proxy runs.

/health also exposes deployment metadata when the proxy was launched through the install subsystem:

```json
{
  "deployment": {
    "profile": "default",
    "preset": "persistent-service",
    "runtime": "python",
    "supervisor": "service",
    "scope": "user"
  }
}
```

The Python-native headroom wrap ... flow checks for a matching persistent deployment on the requested port before it starts a new ephemeral proxy. If an installed deployment exists but is stopped or unhealthy, it attempts to recover it first.

The Docker-native host wrapper does not yet reuse or recover persistent profiles automatically; it still starts a fresh proxy container unless you opt into --no-proxy.

## Claude Code VSCode extension caveat

Persistent Claude deployments default to ENABLE_TOOL_SEARCH=true because the
standalone Claude CLI benefits from deferred tool schemas.

Anthropic's VSCode extension currently does not render those deferred-tool content
blocks correctly through Headroom and can show unsupported content type in the
webview. If your persistent install targets Claude Code inside VSCode, edit
~/.headroom/deploy/<profile>/manifest.json, set
tool_envs.claude.ENABLE_TOOL_SEARCH to "false", then restart the deployment.

Keep ENABLE_TOOL_SEARCH=true for the standalone claude CLI unless you hit the
same renderer limitation there.

## Docker-native relationship

The Docker-native host wrapper and the Python install CLI solve different layers of the runtime story:

- [Docker-Native Install](https://github.com/docs/docker-install) → containerized on-demand CLI, wrapped host-tool flows, and Docker-native persistent-docker lifecycle commands
- headroom install ... → full persistent service, task, and Docker lifecycle management, including provider/user/system mutation

For a no-Python persistent Docker workflow, use the compose-managed proxy path from docker/docker-compose.native.yml:

```bash
export HEADROOM_HOST_HOME="$HOME"
export HEADROOM_WORKSPACE="$PWD"
docker compose -f docker/docker-compose.native.yml up -d proxy
```

That keeps localhost:8787 stable and restarts the proxy automatically.

HEADROOM_WORKSPACE vs HEADROOM_WORKSPACE_DIR

HEADROOM_WORKSPACE (the host-side bind-mount source used by the compose file) is not the same variable as HEADROOM_WORKSPACE_DIR (the canonical Headroom state root inside the container). Both are retained; the compose file sets the latter automatically. See [Filesystem Contract](https://github.com/docs/filesystem-contract) for the full bucket model.

## Related guides

Docker-Native Install

Proxy Server

Filesystem Contract

Configuration
