---
title: "Persistent Installs: Command surface"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/persistent-installs.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Persistent Installs: Command surface."
relates_to: ["headroom-docs-content-docs-persistent-installs", "headroom-docs-content-docs-persistent-installs-3"]
---

# Persistent Installs

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/persistent-installs.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Persistent Installs: Command surface.

## Command surface

```text
headroom install apply
headroom install status
headroom install start
headroom install stop
headroom install restart
headroom install remove
```

`apply` creates or updates a named deployment profile, stores its manifest under `~/.headroom/deploy/<profile>/manifest.json`, applies reversible configuration changes, and starts the selected runtime.

## Presets and runtime kinds

### Presets

- `persistent-service` → native service supervisor
- `persistent-task` → scheduled watchdog / recovery supervisor
- `persistent-docker` → Docker restart policy with no extra OS supervisor

### Runtime kinds

- `--runtime python` runs `headroom proxy` directly
- `--runtime docker` runs Headroom inside Docker while keeping the deployment managed locally

For `persistent-docker`, the runtime is always Docker.

## Configuration scopes

| Scope | What changes |
|---|---|
| `provider` | Tool-specific config surfaces where Headroom can make a precise reversible edit |
| `user` | User-level shell or environment surfaces |
| `system` | Machine-wide shell or environment surfaces |

### Provider scope today

Provider scope is intentionally conservative. The current direct adapters are:

- Claude Code → `~/.claude/settings.json` `env`
- Codex → managed block in `~/.codex/config.toml`
- OpenClaw → existing `wrap openclaw` / `unwrap openclaw` flow
- OpenCode → managed block in `~/.config/opencode/opencode.json`

For Copilot, Aider, Cursor, and broader env-driven setups, prefer `--scope user` or `--scope system`.

## Provider selection

| Option | Meaning |
|---|---|
| `--providers auto` | Detect supported tools on the host and configure the best available defaults |
| `--providers all` | Configure all known targets |
| `--providers manual --target ...` | Configure only the named tools |

Examples:

```bash
headroom install apply --providers auto
headroom install apply --providers all --scope user
headroom install apply --providers manual --target claude --target copilot
```

## Health and wrap behavior

Persistent deployments publish the same `readyz` and `health` endpoints as ad hoc proxy runs.

`/health` also exposes deployment metadata when the proxy was launched through the install subsystem:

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

The Python-native `headroom wrap ...` flow checks for a matching persistent deployment on the requested port before it starts a new ephemeral proxy. If an installed deployment exists but is stopped or unhealthy, it attempts to recover it first.

The Docker-native host wrapper does **not** yet reuse or recover persistent profiles automatically; it still starts a fresh proxy container unless you opt into `--no-proxy`.

## Claude Code VSCode extension caveat

Persistent Claude deployments default to `ENABLE_TOOL_SEARCH=true` because the
standalone Claude CLI benefits from deferred tool schemas.

Anthropic's VSCode extension currently does not render those deferred-tool content
blocks correctly through Headroom and can show `unsupported content type` in the
webview. If your persistent install targets Claude Code inside VSCode, edit
`~/.headroom/deploy/<profile>/manifest.json`, set
`tool_envs.claude.ENABLE_TOOL_SEARCH` to `"false"`, then restart the deployment.

Keep `ENABLE_TOOL_SEARCH=true` for the standalone `claude` CLI unless you hit the
same renderer limitation there.
