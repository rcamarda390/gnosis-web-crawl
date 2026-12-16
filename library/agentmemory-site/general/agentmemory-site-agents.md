---
title: "AgentMemory setup guides"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory setup guides."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-agents-2.md
---

# AgentMemory setup guides

> Source: https://www.agent-memory.dev/agents.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory setup guides.

Choose one connection per client. An MCP connection exposes tools. Automatic capture requires supported hooks or a capture plugin.

## AgentMemory setup guides (continued 1)

- [Claude Code](by-subject/agentmemory-site/agents/agentmemory-site-agents-claude-code.md): Connect MCP tools through ~/.claude.json. Install the Claude Code plugin for automatic capture and memory skills.
- [Codex CLI](by-subject/agentmemory-site/agents/agentmemory-site-agents-codex.md): Connect Codex to the local MCP server. Install the Codex plugin and trust its hooks to capture sessions automatically.
- [Copilot CLI](by-subject/agentmemory-site/agents/agentmemory-site-agents-copilot-cli.md): Connect MCP tools for GitHub Copilot CLI. Use the Copilot plugin for skills and automatic capture.
- [Grok Build](by-subject/agentmemory-site/agents/agentmemory-site-agents-grok-build.md): Grok Build desktop uses the cursor connector for MCP. Add the AgentMemory plugin for automatic capture.
- [Antigravity CLI](by-subject/agentmemory-site/agents/agentmemory-site-agents-antigravity-cli.md): Use this for agy, the successor to Gemini CLI. The CLI and IDE share MCP and hook settings.
- [OpenCode](by-subject/agentmemory-site/agents/agentmemory-site-agents-opencode.md): Connect the MCP bridge through opencode.json. Install the OpenCode capture plugin separately for session history.
- [Devin CLI](by-subject/agentmemory-site/agents/agentmemory-site-agents-devin.md): Configure MCP in Devin’s user settings. Add --with-hooks to capture activity and verify with /hooks in Devin.
- [OpenClaw](by-subject/agentmemory-site/agents/agentmemory-site-agents-openclaw.md): Install native recall, capture and skills in the active OpenClaw profile. Review conversation access before enabling capture.
- [Hermes](by-subject/agentmemory-site/agents/agentmemory-site-agents-hermes.md): Install the memory provider and skills in the active Hermes profile. Keep credentials in that profile.
- [pi](by-subject/agentmemory-site/agents/agentmemory-site-agents-pi.md): Install the Pi extension and skills, reload Pi and run /agentmemory-status to check capture and recall.
- [Oh My Pi](by-subject/agentmemory-site/agents/agentmemory-site-agents-omp.md): Install the native extension and skills. Restart Oh My Pi and check capture and recall with /agentmemory-status.

## AgentMemory setup guides (continued 2)

- [Orca](by-subject/agentmemory-site/agents/agentmemory-site-agents-orca.md): Use the Orca sidebar to search, save and send project memories. Keep tool capture off for agents that already record their work.
- [OpenHuman](by-subject/agentmemory-site/agents/agentmemory-site-agents-openhuman.md): Call the local REST API from your OpenHuman integration. Keep the server secret in the client environment.
- [Antigravity IDE](by-subject/agentmemory-site/agents/agentmemory-site-agents-antigravity.md): MCP and capture hooks for the editor. Skip this step if you already connected Antigravity CLI.
- [Grok Build TUI](by-subject/agentmemory-site/agents/agentmemory-site-agents-grok-build-tui.md): Grok’s terminal plugin adds the project-memory skill and MCP tools. It saves decisions on request. The desktop app uses a separate plugin.
- [Kimi Code CLI](by-subject/agentmemory-site/agents/agentmemory-site-agents-kimi-code-cli.md): Kimi’s plugin includes the memory skills and a local MCP bridge. Save and recall decisions on request.
- [Claude Desktop](by-subject/agentmemory-site/agents/agentmemory-site-agents-claude-desktop.md): Merge this MCP entry into claude_desktop_config.json, then fully quit and reopen Claude Desktop.
- [Warp](by-subject/agentmemory-site/agents/agentmemory-site-agents-warp.md): Register the MCP server in ~/.warp/.mcp.json. Open a new Warp agent session to use the tools.
- [Zed](by-subject/agentmemory-site/agents/agentmemory-site-agents-zed.md): Add AgentMemory under context_servers in Zed settings.json. The connector preserves other context servers.
- [Cline](by-subject/agentmemory-site/agents/agentmemory-site-agents-cline.md): Configure Cline CLI through cline_mcp_settings.json. For the editor extension, use Cline’s MCP Servers settings instead.
- [Continue](by-subject/agentmemory-site/agents/agentmemory-site-agents-continue.md): Connect Continue via ~/.continue/config.yaml. If the file already exists, merge the block printed by the connector.
- [Droid](by-subject/agentmemory-site/agents/agentmemory-site-agents-droid.md): Configure MCP in ~/.factory/mcp.json. Add --with-hooks for capture and check /mcp inside Droid.
