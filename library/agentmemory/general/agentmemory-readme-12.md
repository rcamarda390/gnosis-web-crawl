---
title: "agentmemory README: Antigravity CLI and IDE"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Antigravity CLI and IDE."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-11.md
  - by-subject/agentmemory/general/agentmemory-readme-13.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Antigravity CLI and IDE.

## Antigravity CLI and IDE

For agy, run agentmemory connect antigravity-cli --with-hooks. For the IDE, use agentmemory connect antigravity --with-hooks. Choose one because they [share MCP and hook settings](by-subject/agentmemory/docs/agentmemory-docs-plugins-antigravity.md). The legacy gemini-cli connector targets a different settings file.

## Pi, Oh My Pi and DeepSeek Harness

```bash
agentmemory connect pi --with-mcp
agentmemory connect omp --with-mcp
agentmemory connect dsh --with-hooks
```

Choose the command for your host. Pi and OMP install native recall/capture, offline replay and 18 skills; --with-mcp adds the full toolset. Run /reload in Pi or restart OMP, then check /agentmemory-status. DSH installs MCP and the bundled capture plugin; restart DSH after connecting.

Pi also supports an installable @agentmemory/pi package. See the [Pi package guide](https://github.com/rohitg00/agentmemory/blob/v0.9.36/integrations/pi/) for local installation and npm availability. Use one installation method per host.

Guides: [Pi](https://github.com/rohitg00/agentmemory/blob/v0.9.36/integrations/pi/), [Oh My Pi](https://github.com/rohitg00/agentmemory/blob/v0.9.36/integrations/omp/), [DSH](https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/dsh.md).

## OpenClaw (ClawHub)

agentmemory is listed on ClawHub: [AgentMemory for OpenClaw](https://clawhub.ai/rohitg00/plugins/agentmemory).

```bash
# 1. start the memory server in a separate terminal
npx -y @agentmemory/agentmemory@latest

# 2. install the plugin from ClawHub
openclaw plugins install clawhub:agentmemory
```

Then select agentmemory as the memory plugin and allow it to read conversations in ~/.openclaw/openclaw.json: set plugins.slots.memory to "agentmemory" and plugins.entries.agentmemory.hooks.allowConversationAccess to true. Without conversation access, capture is blocked. Restart OpenClaw and run openclaw config validate.

agentmemory connect openclaw does the same from an installed package: it installs the plugin and skills, selects the memory slot and grants conversation access. Add --with-mcp for the full MCP tool set. Full guide: [integrations/openclaw/](https://github.com/rohitg00/agentmemory/blob/v0.9.36/integrations/openclaw/).

## Hermes Agent (Hermes plugin catalog)

agentmemory is listed in the Hermes plugin catalog: [hermes-agent.nousresearch.com/marketplace/agentmemory](https://hermes-agent.nousresearch.com/marketplace/agentmemory).

```bash
# 1. start the memory server in a separate terminal
npx -y @agentmemory/agentmemory@latest

# 2. install the reviewed catalog entry, then select it as the memory provider
hermes plugins install agentmemory
hermes memory setup
hermes memory status
```

The native provider reads credentials from the active Hermes profile. It does not read ~/.agentmemory/secret or ~/.agentmemory/.env. Run hermes memory setup, choose AgentMemory and enter the server URL. Enter the server secret at the private prompt even if AgentMemory generated it.

Hermes Desktop can install it from the link hermes://plugin/install?catalog=agentmemory. The catalog installs the commit that Hermes reviewed, so it can lag the latest npm release.

agentmemory connect hermes installs the provider and the bundled skills from the installed package instead. Add --with-mcp for the full MCP tool set. Full guide: [integrations/hermes/](https://github.com/rohitg00/agentmemory/blob/v0.9.36/integrations/hermes/).

## Orca (plugin panel)

The Orca plugin adds an agentmemory panel to Orca's sidebar: server status and memory counts, the latest memories of the focused workspace, search, quick saves, Send to agent, and links that open a memory's files and the viewer inside Orca.

```bash
npx -y @agentmemory/agentmemory@latest
orca plugin install https://github.com/rohitg00/agentmemory/tree/main/integrations/orca
```

Capture comes from each agent's own connection, so run agentmemory connect <agent> for the agents you launch in Orca. For an agent you cannot connect, turn on the plugin's Capture agent tool calls setting. Full guide: [integrations/orca/](https://github.com/rohitg00/agentmemory/blob/v0.9.36/integrations/orca/).
