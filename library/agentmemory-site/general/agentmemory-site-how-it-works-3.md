---
title: "Inside AgentMemory: Connect your first agent"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/how-it-works
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Inside AgentMemory: Connect your first agent."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-how-it-works.md
  - by-subject/agentmemory-site/general/agentmemory-site-how-it-works-2.md
---

# Inside AgentMemory

> Source: https://www.agent-memory.dev/how-it-works · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Inside AgentMemory: Connect your first agent.

## Connect your first agent

### Run setup in a terminal

Use Node.js 20 or newer. Keep the server running, then follow your agent’s setup below.

### Choose your agent

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-claude-code.md)

60 results

- Claude Code
- Codex CLI
- Copilot CLI
- Grok Build
- Antigravity CLI
- OpenCode
- Devin CLI
- OpenClaw
- Hermes
- pi
- Oh My Pi
- Orca
- OpenHuman
- Antigravity IDE
- Grok Build TUI
- Kimi Code CLI
- Claude Desktop
- Warp
- Zed
- Cline
- Continue
- Droid
- Kiro
- Qwen Code
- DeepSeek Harness
- Roo Code
- Kilo Code
- Goose
- Aider
- AiderDesk
- Amazon Q Developer
- Amp
- AstrBot
- Augment Code
- BoltAI
- Code Studio
- CodeArts Agent
- CodeBuddy
- Command Code
- Cortex Code
- Crush
- Deep Agents Code
- Dexto
- Docker Agent
- ForgeCode
- IBM Bob
- Jan
- Junie
- LM Studio
- Mistral Vibe
- Neovate Code
- OpenHands CLI
- Pochi
- Qoder CLI
- Rovo Dev CLI
- Tabnine CLI
- TRAE
- VS Code
- Xum
- Zencoder

### Add memory skills

Teach your agent when to save decisions, recall context and hand off work. Skip this if your plugin includes skills. [Browse skills](https://github.com/rohitg00/agentmemory/tree/main/plugin/skills)

Connect a custom client over MCP or REST

Merge this JSON at the root of your client’s configuration file. If mcpServers already exists, add only its agentmemory entry. On Windows, use cmd as the command and start the arguments with /c and npx.

```
{
  "mcpServers": {
    "agentmemory": {
      "command": "npx",
      "args": ["-y", "@agentmemory/mcp"]
    }
  }
}
```

Check saved memories in the [local viewer](http://127.0.0.1:3113/) after setup.

[Installation guide](https://github.com/rohitg00/agentmemory/blob/main/INSTALL_FOR_AGENTS.md)
