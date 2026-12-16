---
title: "AgentMemory setup guides: AgentMemory setup guides (continued 3)"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory setup guides: AgentMemory setup guides (continued 3)."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-agents.md
  - by-subject/agentmemory-site/general/agentmemory-site-agents-3.md
---

# AgentMemory setup guides

> Source: https://www.agent-memory.dev/agents.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory setup guides: AgentMemory setup guides (continued 3).

## AgentMemory setup guides (continued 3)

- [Kiro](by-subject/agentmemory-site/agents/agentmemory-site-agents-kiro.md): Configure the user MCP server in ~/.kiro/settings/mcp.json. Check workspace overrides if the tools are missing.
- [Qwen Code](by-subject/agentmemory-site/agents/agentmemory-site-agents-qwen.md): The Qwen extension adds project memory instructions and MCP tools for explicit saves and recall.
- [DeepSeek Harness](by-subject/agentmemory-site/agents/agentmemory-site-agents-dsh.md): Connect MCP and capture hooks through the home profile patch. Check for the agentmemory tools in a new session.
- [Roo Code](by-subject/agentmemory-site/agents/agentmemory-site-agents-roo-code.md): Open MCP Servers in Roo Code and merge this entry into the existing MCP configuration.
- [Kilo Code](by-subject/agentmemory-site/agents/agentmemory-site-agents-kilo-code.md): Merge this local server into your project’s kilo.json.
- [Goose](by-subject/agentmemory-site/agents/agentmemory-site-agents-goose.md): In Settings, open Extensions and add a custom stdio extension with this command.
- [Aider](by-subject/agentmemory-site/agents/agentmemory-site-agents-aider.md): Run this REST request alongside Aider to retrieve prior decisions. Share only relevant results with your session.
- [AiderDesk](by-subject/agentmemory-site/agents/agentmemory-site-agents-aiderdesk.md): In Settings, open MCP Servers. Choose a project or Global, then select Add and paste the JSON.
- [Amazon Q Developer](by-subject/agentmemory-site/agents/agentmemory-site-agents-amazon-q-developer.md): In the IDE chat, open Tools and add a stdio server. Enter npx as the command, then add -y and @agentmemory/mcp as separate arguments.
- [Amp](by-subject/agentmemory-site/agents/agentmemory-site-agents-amp.md): Use the Amp CLI to register a local MCP server in your user settings.
- [AstrBot](by-subject/agentmemory-site/agents/agentmemory-site-agents-astrbot.md): In Extensions, add an MCP server using stdio. Enter npx as the command, then add -y and @agentmemory/mcp as separate arguments.
- [Augment Code](by-subject/agentmemory-site/agents/agentmemory-site-agents-augment-code.md): Open MCP in Augment settings and choose Import from JSON.

## AgentMemory setup guides (continued 4)

- [BoltAI](by-subject/agentmemory-site/agents/agentmemory-site-agents-boltai.md): Add a local MCP server in BoltAI and import this configuration.
- [Code Studio](by-subject/agentmemory-site/agents/agentmemory-site-agents-code-studio.md): In Settings, open MCP Servers and choose Custom Server. Add a server with Command (stdio).
- [CodeArts Agent](by-subject/agentmemory-site/agents/agentmemory-site-agents-codearts-agent.md): In Settings, open MCP and select Configure MCP. Merge this entry into mcp_settings.json.
- [CodeBuddy](by-subject/agentmemory-site/agents/agentmemory-site-agents-codebuddy.md): Add a user-level MCP server with the CodeBuddy CLI.
- [Command Code](by-subject/agentmemory-site/agents/agentmemory-site-agents-command-code.md): Register the server from your terminal using the Command Code CLI.
- [Cortex Code](by-subject/agentmemory-site/agents/agentmemory-site-agents-cortex-code.md): Merge this entry into ~/.snowflake/cortex/mcp.json for Cortex Code CLI.
- [Crush](by-subject/agentmemory-site/agents/agentmemory-site-agents-crush.md): Add the server under mcp in your project’s crush.json.
- [Deep Agents Code](by-subject/agentmemory-site/agents/agentmemory-site-agents-deep-agents-code.md): Merge this entry into ~/.deepagents/.mcp.json. Run /mcp in a new session to inspect the tools.
- [Dexto](by-subject/agentmemory-site/agents/agentmemory-site-agents-dexto.md): Add this server under mcpServers in your agent’s YAML configuration.
- [Docker Agent](by-subject/agentmemory-site/agents/agentmemory-site-agents-docker-agent.md): Add this toolset to your agent in the YAML file. Run the agent on the same host as AgentMemory.
- [ForgeCode](by-subject/agentmemory-site/agents/agentmemory-site-agents-forgecode.md): In Settings, open Extensions, then MCP servers. Import the JSON configuration.
- [IBM Bob](by-subject/agentmemory-site/agents/agentmemory-site-agents-ibm-bob.md): Merge this entry into ~/.bob/settings/mcp.json for Bob Shell.
- [Jan](by-subject/agentmemory-site/agents/agentmemory-site-agents-jan.md): In Settings, add an MCP server with STDIO transport. Enter npx as the command and -y and @agentmemory/mcp as separate arguments.
- [Junie](by-subject/agentmemory-site/agents/agentmemory-site-agents-junie.md): Merge this entry into ~/.junie/mcp/mcp.json for Junie CLI.
