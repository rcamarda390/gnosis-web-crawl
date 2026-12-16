---
title: "Upgrade agentmemory"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/upgrade.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Upgrade agentmemory."
relates_to:
---

# Upgrade agentmemory

> Source: https://www.agent-memory.dev/docs/upgrade.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Upgrade agentmemory.

> Update agentmemory to a new version with npx or a global npm install, keep your memory data, and refresh hooks and services afterward.

This page is about a new version of agentmemory itself. To change a saved memory, see [Update and delete memories](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-update-memories.md). For the Docker image, see [Docker: Upgrade](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-docker.md).

Installing a new package does not move memory data or settings. Preserve both the data directory and ~/.agentmemory (including the secret), and restart with the same --instance, --port, and --data-dir options you used before.

## Before you start

1. Check the version that runs now. agentmemory status prints it in the Connected line.
2. Check the newest version: npm view @agentmemory/agentmemory version.
3. Read the [changelog](by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview.md) for the versions between the two.
4. For a store you cannot lose, stop agentmemory and copy the data directory and ~/.agentmemory. See [Where the data lives](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).

## Upgrade

Stop the old version with the CLI that started it. Then start the new version.

> [tab] npx
>
> ```bash theme={"dark"}
> npx @agentmemory/agentmemory stop
> npx -y @agentmemory/agentmemory@latest
> ```
>
> npx keeps a cache for each version. @latest makes it fetch the newest one. If npx still starts an old version, clear the cache once: delete ~/.npm/_npx on macOS and Linux, or %LOCALAPPDATA%\npm-cache\_npx on Windows.

> [tab] Global install
>
> ```bash theme={"dark"}
> agentmemory stop
> npm install -g @agentmemory/agentmemory@latest
> agentmemory
> ```

AgentMemory currently pins iii 0.25.1. Its Worker Compose project pins the state and HTTP workers independently (state@0.22.22 and http@0.22.8). The CLI can install a verified engine under ~/.agentmemory/bin without overwriting a user-managed global iii binary, and does not adopt a running engine with a mismatched version. A first start that needs to download the engine or workers needs network access.

## After the upgrade

| If you use | Do this |
| - | - |
| Hooks installed with connect <agent> --with-hooks (Claude Code, Codex, Droid, Antigravity) | Run agentmemory connect <agent> --with-hooks again. The hook paths include the package folder, and that folder changes with the version |
| Pi, Oh My Pi, or DeepSeek Harness | Run the same connect command again to refresh the bundled paths |
| A plugin from an agent's plugin marketplace | Update the plugin in that agent |
| A systemd or launchd service | Stop the service, run agentmemory and then agentmemory stop, and start the service. This writes the Compose file again with the new worker versions. See [Background service](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md) |
| The MCP server only (npx -y @agentmemory/mcp) | Restart the agent, so that it starts the MCP server again. If it still runs an old version, clear the npx cache as described above |

Then check the result:

```bash theme={"dark"}
agentmemory status
agentmemory doctor --dry-run
```

status shows the new version. doctor reports an engine that does not match the pin. See [Doctor checks](by-subject/agentmemory-site/docs/agentmemory-site-docs-doctor.md).

Some releases change stored data at the first start. [First start after an upgrade](by-subject/agentmemory-site/docs/agentmemory-site-docs-durability.md) lists these changes. If you come from a version that used an older engine, also read the [iii 0.25 upgrade guide](https://github.com/rohitg00/agentmemory/blob/main/docs/upgrades/iii-0.25.md).

## The upgrade command

agentmemory upgrade is a maintenance command for a source checkout. It runs npm install (or pnpm install) in the current folder when that folder has a package.json, and it can run the engine install script again. It does not install a newer agentmemory package. Use the steps above for that.
