---
title: "Connectors: Verify a handoff"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/connectors.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Connectors: Verify a handoff."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors-3.md
---

# Connectors

> Source: https://www.agent-memory.dev/docs/connectors.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Connectors: Verify a handoff.

## Verify a handoff

Use a disposable project on your personal server. For cloud workers or teams with different permissions, use [workspaces](by-subject/agentmemory-site/docs/agentmemory-site-docs-sharing.md).

1. Pick a fresh marker and a harmless command. Ask your client to call memory_save with project set to your test project, type set to workflow and content such as orchid7f23 Project test command is pytest -q. Replace the example marker and command. Keep the returned memory ID.
2. Open a new session in the same client or a second client on that server. Ask it to call memory_recall with the same project, the marker as query and targetLayer set to memory. Leave the command and ID out of the prompt.
3. Check the tool result for both the command and the original ID. If either is missing, check the project, tool permissions and npx -y @agentmemory/agentmemory@latest status. Keep credentials out of chat.

## Official listings

AgentMemory is also listed in these catalogs:

| Catalog | Install | Notes |
| - | - | - |
| [OpenAI plugin directory](https://chatgpt.com/plugins/plugins_6ac50a1b89948191906ff15c72357972) | Install from the directory in Codex | Installs skills only. Run connect codex to wire the MCP server. See [Codex](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-codex.md) |
| [Hermes plugin catalog](https://hermes-agent.nousresearch.com/marketplace/agentmemory) | hermes plugins install agentmemory | The catalog pins a reviewed commit and can lag the latest release. See [Hermes Agent](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-hermes.md) |
| [ClawHub](https://clawhub.ai/plugins/agentmemory) | openclaw plugins install clawhub:agentmemory | See [OpenClaw](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-openclaw.md) |

Start the AgentMemory server before you use any listing. The listings install the agent side only.

## Flags

| Flag | Effect |
| - | - |
| --all | Wire every detected agent in one run |
| --dry-run | Print what would change without touching any file |
| --force | Re-install over an existing agentmemory entry |
| --with-hooks | Also install native auto-capture hooks where the agent supports them: Claude Code (~/.claude/settings.json), Codex (~/.codex/hooks.json), Droid (~/.factory/hooks.json), Antigravity and Antigravity CLI (shared ~/.gemini/config/hooks.json), and DeepSeek Harness (bundled native capture plugin). Runs even when MCP is already wired, except Codex: when the MCP entry already exists, connect codex --with-hooks skips hook installation unless you also pass --force |
| --with-mcp | Add the full MCP toolset to native Pi, OMP, Hermes, or OpenClaw setup; review each guide for scope and credential requirements |
| --no-guidelines | Skip the memory-usage guideline that is otherwise written into each agent's rules file |

> [!NOTE]
>
> On Windows, automated connect supports only copilot-cli; every other agent needs manual setup there. On macOS and Linux all adapters run.

> [!NOTE]
>
> Hook installs reference absolute paths under the bundled plugin/ directory of the installed package. Re-run connect <agent> --with-hooks after upgrading agentmemory so the paths stay current.

> [!NOTE]
>
> Most MCP adapters launch @agentmemory/mcp; native connectors can use the installed package's bundled runtime. Loopback clients normally discover local credentials, while remote endpoints need an explicit token. Hermes's native provider uses Hermes-managed scoped credentials and requires hermes memory setup. See each integration guide.

## Available adapters

This table lists connect adapters. [Grok Build TUI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-grok-build.md) and [Kimi Code CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-kimi-code.md) use their own plugin installers.
