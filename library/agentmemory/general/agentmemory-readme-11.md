---
title: "agentmemory README: Hermes Agent (Hermes plugin catalog)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: Hermes Agent (Hermes plugin catalog)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-10.md
  - by-subject/agentmemory/general/agentmemory-readme-12.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: Hermes Agent (Hermes plugin catalog).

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

In hermes memory setup, select AgentMemory and enter the server URL and its secret. Hermes Desktop can install it from the link hermes://plugin/install?catalog=agentmemory. The catalog installs the commit that Hermes reviewed, so it can lag the latest npm release.

agentmemory connect hermes installs the provider and the bundled skills from the installed package instead. Add --with-mcp for the full MCP tool set. Full guide: [integrations/hermes/](https://github.com/rohitg00/agentmemory/blob/HEAD/integrations/hermes/).

## Orca (plugin panel)

The Orca plugin adds an agentmemory panel to Orca's sidebar: server status and memory counts, the latest memories of the focused workspace, search, quick saves, Send to agent, and links that open a memory's files and the viewer inside Orca.

```bash
npx -y @agentmemory/agentmemory@latest
orca plugin install https://github.com/rohitg00/agentmemory/tree/main/integrations/orca
```

Capture comes from each agent's own connection, so run agentmemory connect <agent> for the agents you launch in Orca. For an agent you cannot connect, turn on the plugin's Capture agent tool calls setting. Full guide: [integrations/orca/](https://github.com/rohitg00/agentmemory/blob/HEAD/integrations/orca/).

## Other agents

Start the memory server: npx -y @agentmemory/agentmemory@latest

#### Native skills via npx skills add

agentmemory ships 17 skills in the Claude-Code-style <dir>/SKILL.md format: 9 invocable action skills (remember, recall, recap, handoff, forget, lesson, commit-context, commit-history, session-history) and 8 reference skills the agent loads on demand (memory-discipline, agentmemory-mcp-tools, agentmemory-rest-api, agentmemory-config, agentmemory-agents, agentmemory-hooks, agentmemory-architecture, write-agentmemory-skill). The reference skills carry data tables generated from source, so they never drift. The [skills](https://npmjs.com/package/skills) CLI by vercel-labs auto-installs them into the calling agent's native skill directory across supported agents (Claude Code, Cursor, Cline, Continue, Droid, Warp, Codex, Antigravity, Kiro, OpenCode, Goose, Roo, Trae, Windsurf, and more):

```bash
npx skills add rohitg00/agentmemory -y          # auto-detects the calling agent
npx skills add rohitg00/agentmemory -y -a warp  # explicit agent
npx skills add rohitg00/agentmemory -y -a '*'   # install to every installed agent
```

This is complementary to agentmemory connect <agent>:

- agentmemory connect <agent> normally writes the MCP server config. Hermes, OpenClaw, Pi and Oh My Pi install their native integration and bundled skills by default; MCP is opt-in with --with-mcp.
- npx skills add rohitg00/agentmemory installs skills for agents without native bundled skills. Skip this step for Hermes, OpenClaw, Pi and Oh My Pi; their native connectors already install the skills.

For the few agents the skills CLI doesn't cover yet (Zed v1.3.x and below), drop the 17 SKILL.md files under the agent's native skill directory yourself; the same format works everywhere.

#### Standard MCP block

The agentmemory entry is the same MCP server block across every host that uses the mcpServers shape (Cursor, Claude Desktop, Cline, Roo Code, Gemini CLI, OpenClaw):
