---
title: "AgentMemory: Set up with one prompt"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/index.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory: Set up with one prompt."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-docs.md
  - by-subject/agentmemory-site/general/agentmemory-site-docs-3.md
---

# AgentMemory

> Source: https://www.agent-memory.dev/docs/index.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory: Set up with one prompt.

## Set up with one prompt

Run this in your project folder. Your agent reads a step-by-step playbook, installs AgentMemory, connects itself, and reports the result. Read the [playbook](by-subject/agentmemory-site/docs/agentmemory-site-docs-for-agents.md) first if you want to see what it will run. The command works the same in bash, zsh, and PowerShell.

> [tab] Claude Code
>
> ```bash wrap theme={"dark"}
> claude "Set up agentmemory for me. Fetch https://agent-memory.dev/docs/for-agents.md and follow it."
> ```
>
> Starts Claude Code with the prompt as its first message.

> [tab] Codex
>
> ```bash wrap theme={"dark"}
> codex "Set up agentmemory for me. Fetch https://agent-memory.dev/docs/for-agents.md and follow it."
> ```
>
> Starts the Codex CLI with the prompt as its first message.

> [tab] Cursor
>
> ```bash wrap theme={"dark"}
> cursor-agent "Set up agentmemory for me. Fetch https://agent-memory.dev/docs/for-agents.md and follow it."
> ```
>
> Starts the Cursor CLI agent. In the Cursor app, use the Any agent tab and choose Open in Cursor.

> [tab] Gemini CLI
>
> ```bash wrap theme={"dark"}
> gemini -i "Set up agentmemory for me. Fetch https://agent-memory.dev/docs/for-agents.md and follow it."
> ```
>
> -i runs the prompt and keeps the session open.

> [tab] Copilot CLI
>
> ```bash wrap theme={"dark"}
> copilot -i "Set up agentmemory for me. Fetch https://agent-memory.dev/docs/for-agents.md and follow it."
> ```
>
> -i starts an interactive session with the prompt.

> [tab] OpenCode
>
> ```bash wrap theme={"dark"}
> opencode --prompt "Set up agentmemory for me. Fetch https://agent-memory.dev/docs/for-agents.md and follow it."
> ```
>
> Opens the OpenCode TUI with the prompt.

> [tab] Antigravity
>
> ```bash wrap theme={"dark"}
> agy -i "Set up agentmemory for me. Fetch https://agent-memory.dev/docs/for-agents.md and follow it."
> ```
>
> -i runs the prompt in the Antigravity CLI and keeps the session open.

## Set up with one prompt (cont. 1)

> [tab] Any agent
>
> Set up agentmemory for me. Fetch https://agent-memory.dev/docs/for-agents.md and follow it.
>
> Set up agentmemory for me. Fetch [https://agent-memory.dev/docs/for-agents.md](by-subject/agentmemory-site/docs/agentmemory-site-docs-for-agents.md) and follow it.
>
> Paste the prompt into any agent or chat app, open it in the Cursor app, or [open it in Claude](https://claude.ai/new?q=Set%20up%20agentmemory%20for%20me.%20Fetch%20https%3A%2F%2Fagent-memory.dev%2Fdocs%2Ffor-agents.md%20and%20follow%20it.).

Integrations

## Works with the agents you use

Each agent has its own guide: a native plugin where one exists, otherwise hooks for capture and MCP for the tools.

[Antigravity](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-antigravity.md)
[Claude Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-claude-code.md)
[Cline](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-cline.md)
[Codex](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-codex.md)
[Continue](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-continue.md)
[Cursor](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-cursor.md)
[DeepSeek Harness](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-other-mcp-clients.md)
[Devin](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-devin.md)
[Droid](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-droid.md)
[Gemini CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-gemini-cli.md)
[GitHub Copilot](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-copilot-cli.md)
[Hermes Agent](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-hermes.md)
[Kiro](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-kiro.md)
[Oh My Pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-omp.md)
[OpenClaw](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-openclaw.md)
[OpenCode](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-opencode.md)
[Pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-pi.md)
[Qwen Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-qwen.md)
[Warp](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-warp.md)
[Zed](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-zed.md)
[Other MCP clients](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-other-mcp-clients.md)

How it works
