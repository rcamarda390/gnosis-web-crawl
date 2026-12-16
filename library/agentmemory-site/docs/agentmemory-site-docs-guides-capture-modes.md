---
title: "MCP only or hooks"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/guides/capture-modes.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use MCP only or hooks."
relates_to:
---

# MCP only or hooks

> Source: https://www.agent-memory.dev/docs/guides/capture-modes.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP only or hooks.

> What agentmemory records with MCP alone, what hooks add, and how to turn hooks on.
agentmemory has two ways to get data from an agent. They do different jobs.
| | MCP only | Hooks (with or without MCP) |
| - | - | - |
| Who starts a write | The agent, when it decides to call a tool such as memory\_save | The agent host, on every lifecycle event |
| Prompts, tool calls, and failures | Not recorded | Recorded as observations |
| Sessions in the viewer | Only what the agent saves | Every session, with its observations |
| Session summaries and later consolidation | Nothing to summarize | Run on the captured sessions when an LLM provider is chosen |
| Recall | The agent calls memory\_recall or memory\_smart\_search | The same tools. Hooks can also add context at session start when AGENTMEMORY\_INJECT\_CONTEXT=true |

## MCP only records nothing on its own

The MCP server gives the agent memory tools. It does not watch the session. With MCP alone, agentmemory stores a memory only when the agent calls a tool such as memory\_save or memory\_lesson\_save. If the agent never calls a tool, the store stays empty.
For MCP-only agents, agentmemory connect writes a memory-usage guideline into the agent's rules file. The guideline tells the agent when to recall and when to save. The agent can still skip it.

## Turn hooks on

Hooks are commands that the agent host runs on events such as session start, prompt submit, and tool use. Each hook sends the event to POST /agentmemory/observe.
Use one of these, depending on the agent:
\* \*\*Install the plugin\*\* where one exists: Claude Code, Codex, Cursor, and GitHub Copilot CLI. The plugin registers the hooks, the skills, and the MCP server.
\* \*\*Run connect with --with-hooks\*\* for Claude Code, Codex, Droid, Antigravity, Antigravity CLI, and DeepSeek Harness:
```bash theme={"dark"}
npx @agentmemory/agentmemory connect claude-code --with-hooks
```
\* \*\*Use the native integration\*\* for agents that load agentmemory as an extension or memory provider, such as Hermes, OpenClaw, OpenCode, Pi, and Oh My Pi.
Enable one hook installation per agent. A plugin and a user-scope copy of the same hooks both fire, and every event is stored twice.
Each [integration page](by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md) says which path the agent supports.

## Check that hooks run

1. Run one prompt in the agent.
2. Open the viewer at http://localhost:3113. The Sessions tab shows a live session with observations.
3. Run npx @agentmemory/agentmemory doctor. For Claude Code, the check "Claude Code plugin hooks registered" reads the Claude Code debug log.
If the Sessions tab stays empty:
\* \*\*Codex:\*\* trust the hooks in the interactive codex TUI. Untrusted hooks do not run.
\* \*\*After an upgrade:\*\* user-scope hooks point at the old package folder. Run connect  --with-hooks again.
\* \*\*Remote server over http://:\*\* hooks send nothing to a non-loopback http:// URL. Use HTTPS.
\* \*\*Server down:\*\* hooks keep events in a local spool and send them later. Run npx @agentmemory/agentmemory capture to see the spool.

## What hooks record

For Claude Code, the hooks record prompts, tool names, tool inputs and outputs, the final assistant reply, and session, subagent, and task events. Hooks skip agentmemory's own memory\_\* tools. AGENTMEMORY\_CAPTURE\_ALLOW, AGENTMEMORY\_CAPTURE\_DENY, and AGENTMEMORY\_CAPTURE\_OUTPUT\_MAX limit what is kept. See [Configuration](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md).
