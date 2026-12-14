---
title: "Agent Memory for local Codex"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/plugins/codex-local.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Agent Memory for local Codex."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-plugins-codex-local-2.md
---

# Agent Memory for local Codex

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/plugins/codex-local.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Agent Memory for local Codex.

The local plugin connects Codex to a running Agent Memory daemon through a bundled
stdio MCP bridge. Agents configured against that daemon share its personal store.
The plugin includes skills, the daemon's enabled tools, resources and prompts.
The local package includes optional capture hooks. The review package omits them.

The daemon controls tool discovery. AGENTMEMORY_TOOLS=core limits the list.
Slot tools require AGENTMEMORY_SLOTS=true and the full tool mode. Reconnect
after restarting the daemon with new settings. For team data and scheduled jobs,
set up a [workspace connection](https://github.com/rohitg00/agentmemory/blob/main/docs/workspaces.md)
with a separate token. The bundled bridge serves personal tools.

## Official listing

The [OpenAI plugin directory](https://chatgpt.com/plugins/plugins_6ac50a1b89948191906ff15c72357972)
package contains skills only and can lag this checkout. Start the daemon in one
terminal, then run agentmemory connect codex in another and restart Codex.
Choose the repository plugin instead if you want the bridge and hooks bundled.

## Build and try the current source

Use Node.js 20 or later. Packaging uses zip on macOS and Linux and the system
tar.exe on Windows. Run these commands from the repository root.

```sh
npm install --legacy-peer-deps --no-audit --no-fund
npm run plugin:pack:codex
node dist/cli.mjs
```

The final command starts Agent Memory and may offer to install its pinned iii
engine. Keep the daemon running. In another terminal, use node dist/cli.mjs status
to check it. Use the built runtime when testing unreleased main; the published npm
package can lag the checkout.

Packaging creates dist/plugins/agentmemory-codex-local/ and a versioned ZIP.
The archive has .codex-plugin/plugin.json and .mcp.json at its root, and
contains the bundled bridge, shared skills, icon, and supported hook scripts.
It excludes the Claude and Copilot manifests so their defaults cannot override
Codex configuration. build-info.json records the base revision and archive hashes;
uncommitted changes are included in the build, so it is not a release attestation.

Install the built folder through its generated local marketplace:

agentmemory-local-preview names this local test marketplace. It is not an npm
package or a public directory listing.

```sh
codex plugin marketplace add ./dist/plugins
codex plugin add agentmemory@agentmemory-local-preview
```

Restart Codex, inspect its MCP connection, and run the onboarding starter prompt.
Local installation copies the plugin into Codex's cache. After changing source,
rebuild and refresh or reinstall the preview; editing the source folder alone
does not update an installed copy.

To install the repository plugin from main, use the repository marketplace.

```sh
codex plugin marketplace add rohitg00/agentmemory
codex plugin add agentmemory@agentmemory
```

Those marketplace commands track published repository content. They do not install
unpublished changes from your working tree. Restart Codex after installation.
