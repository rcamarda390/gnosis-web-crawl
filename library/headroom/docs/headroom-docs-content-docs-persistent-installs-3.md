---
title: "Persistent Installs: Presets and runtime kinds"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/persistent-installs.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Persistent Installs: Presets and runtime kinds."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-persistent-installs.md
  - by-subject/headroom/docs/headroom-docs-content-docs-persistent-installs-2.md
  - by-subject/headroom/docs/headroom-docs-content-docs-persistent-installs-4.md
---

# Persistent Installs

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/persistent-installs.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Persistent Installs: Presets and runtime kinds.

## Presets and runtime kinds

### Presets

- persistent-service → native service supervisor
- persistent-task → scheduled watchdog / recovery supervisor
- persistent-docker → Docker restart policy with no extra OS supervisor

### Runtime kinds

- --runtime python runs headroom proxy directly
- --runtime docker runs Headroom inside Docker while keeping the deployment managed locally

For persistent-docker, the runtime is always Docker.

## Configuration scopes

| Scope | What changes |
|---|---|
| provider | Tool-specific config surfaces where Headroom can make a precise reversible edit |
| user | User-level shell or environment surfaces |
| system | Machine-wide shell or environment surfaces |

## Provider scope today

Provider scope is intentionally conservative. The current direct adapters are:

- Claude Code → ~/.claude/settings.json env
- Codex → managed block in ~/.codex/config.toml
- OpenClaw → existing wrap openclaw / unwrap openclaw flow
- OpenCode → managed block in ~/.config/opencode/opencode.json

For OpenCode provider scope, reapplying the deployment, restarting it, or
recovering a stopped proxy removes and reinjects only the managed headroom
provider. Later edits to themes, other providers, and MCP configuration stay
intact. JSONC input may contain comments and trailing commas.
Active configuration is serialized as JSON; original formatting and comments
are preserved in the snapshot. The original <config filename>.headroom-backup
is kept across these transitions for both .json and .jsonc configurations.
Final headroom install remove restores that original snapshot and deletes the
backup, including after a stop and manifest reload.

Existing JSONC snapshots using the older <name>.json.headroom-backup filename
are migrated only when the canonical backup is absent. When a sibling .json
config or a canonical snapshot already exists, Headroom preserves the ambiguous
legacy backup in place and creates a <name>.json.headroom-backup.jsonc-migration-blocked
marker. This marker survives removal and prevents later installs from claiming
the legacy backup, even after the conflicting config or snapshot disappears.
The legacy bytes remain available for manual recovery; copy them to the intended
config only after inspecting them. Keep the marker to prevent automatic migration.
If the marker cannot be created, the operation fails before changing the config
or consuming its canonical snapshot.

## Provider scope today (cont. 1)

Backup ownership follows the config path recorded in the deployment, not a
later OPENCODE_CONFIG value. A successful replacement restores snapshots for
retired config paths and transfers any pending restoration to the new manifest.
If restoration fails, the replacement remains active; resolve the filesystem
error and retry headroom install apply to complete it.

Failed replacement cleanup consumes snapshots newly created by that attempt,
but preserves snapshots owned by the previous deployment for recovery.

For Copilot, Aider, Cursor, and broader env-driven setups, prefer --scope user or --scope system.

## Provider selection

| Option | Meaning |
|---|---|
| --providers auto | Detect supported tools on the host and configure the best available defaults |
| --providers all | Configure all known targets |
| --providers manual --target ... | Configure only the named tools |

Examples:

```bash
headroom install apply --providers auto
headroom install apply --providers all --scope user
headroom install apply --providers manual --target claude --target copilot
```
