---
title: "Memory at work: Said by people who use it."
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/use-cases
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Memory at work: Said by people who use it.."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-use-cases.md
---

# Memory at work

> Source: https://www.agent-memory.dev/use-cases · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Memory at work: Said by people who use it..

## Said by people who use it.

Every quote links to where it was said.

- > I backfilled agent memory on my past month's Cursor agent transcripts. It was surprisingly accurate. Picked up on things that I moved away from.

Peter NeyraBackfilled a month of Cursor transcripts [source](https://www.producthunt.com/p/agent-memory-dev/how-do-you-found-agentmemory-so-far-happy-to-help?comment=5379518)
- > Tackles one of the biggest pain points with coding agents: losing useful project context across sessions without bloating the context window.

Alper TayfurProduct Hunt launch thread [source](https://www.producthunt.com/p/agent-memory-dev/how-do-you-found-agentmemory-so-far-happy-to-help)
- > Memory often becomes just more noise over time. Agentmemory feels more intentional compared to a lot of tools in this space.

Thomas HallProduct Hunt launch thread [source](https://www.producthunt.com/p/agent-memory-dev/how-do-you-found-agentmemory-so-far-happy-to-help)
- > Been using it for 2 weeks, and I definitely see improvements.

Pranav PrakashTwo weeks of daily use [source](https://www.producthunt.com/p/agent-memory-dev/how-do-you-found-agentmemory-so-far-happy-to-help)

Install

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
