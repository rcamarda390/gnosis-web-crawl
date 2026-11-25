---
title: "Agent Memory for local Codex"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/plugins/codex-local.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use Agent Memory for local Codex."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-plugins-codex-local-2.md
---

# Agent Memory for local Codex

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/plugins/codex-local.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use Agent Memory for local Codex.

The plugin connects Codex to your running Agent Memory daemon through a bundled
stdio MCP bridge. It uses the same store as your configured Claude Code client.
It includes 17 shared skills, the daemon's enabled tools, three fixed resources,
three resource templates, and three prompts. The default daemon exposes 54 tools;
features such as embeddings, reflection, and team operations still need their
normal runtime configuration. Six optional hooks provide automatic capture on
Codex versions that support and trust them.

## Official listing

Agent Memory is listed in the [OpenAI plugin directory](https://chatgpt.com/plugins/plugins_6ac50a1b89948191906ff15c72357972). The listed package contains the 17 skills only. Run agentmemory connect codex to wire the MCP server so the skills can call the memory tools. The plugin described below adds the MCP bridge and hooks in one package.

## Build and try the current source

Use Node.js 20+ and the system zip utility on macOS or Linux. From the repository:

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

After the feature is released in the repository, marketplace installation is:

```sh
codex plugin marketplace add rohitg00/agentmemory
codex plugin add agentmemory@agentmemory
```

Those marketplace commands track published repository content. They do not install
unpublished changes from your working tree. Restart Codex after installation.
