---
title: "Best practices for using AI in VS Code: Optimize your project for AI"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/best-practices.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Best practices for using AI in VS Code: Optimize your project for AI."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices-3.md
---

# Best practices for using AI in VS Code

> Source: https://code.visualstudio.com/docs/agents/best-practices.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Best practices for using AI in VS Code: Optimize your project for AI.

## Optimize your project for AI

Add customizations when the agent repeatedly misses a convention or workflow that it can't infer from your code. Run Chat: Open Customizations to open the [Agent Customizations editor](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) for your selected session.

VS Code supports several mechanisms to configure AI behavior for your project. Run Chat: Open Customizations to open the [Agent Customizations editor](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) and create customizations for your selected harness.

| Mechanism | Best for | Get started |
|-----------|----------|-------------|
| [Custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) | Project-wide coding standards and architectural context | Type /init to generate always-on instructions for your project |
| [Custom agents](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) | Specialized workflows or personas (TDD, security audit) | Select Agents, then New Agent next to Workspace in the Agent Customizations editor |
| [Skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) | Domain-specific capabilities (testing, deployment) | Select Skills, then New Skill next to Workspace in the Agent Customizations editor |
| [Tools and MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) | Connecting to external systems (databases, APIs, CLIs) | Configure in mcp.json |

Verify one customization on a representative task before adding more. Follow the [project customization guide](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide.md) for a before-and-after comparison.

## Manage context and sessions

Choose an approach based on the problem you're solving:

* A long conversation is losing focus: [Compact the conversation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md), specifying what to retain, or start a fresh chat with a concise summary.
* You want to compare approaches: [Fork the conversation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) to retain its history. A fork doesn't isolate file changes.
* Independent tasks need to run in parallel: Use [separate worktrees](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks.md) when their changes must stay separate. Review each result before integrating it.
* One task needs a focused investigation: Ask a [subagent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md) to investigate a bounded question and report back.

## Optimize AI credit usage

If usage is higher than expected, first check task scope, relevant context, and repeated failed attempts. Planning before implementation and correcting the agent early can avoid work you would otherwise discard.

Use the [AI credit usage guide](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md) to compare cost with result quality. If session metrics indicate low cache reuse, use the [Cache Explorer](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-cache-explorer.md) to investigate it rather than treating cache tuning as a prerequisite for coding.

## Work with large codebases

Start with a bounded behavior or component instead of asking the agent to understand the entire repository. [Workspace context](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context.md) explains how search and indexing help locate relevant code.

For monorepos or projects with multiple services, use [multi-root workspaces](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces.md) to scope the workspace, and record non-obvious module boundaries in [project instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md). [Exclude generated and noisy files from search](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context.md) to keep searches focused.

## Next steps

* [Find a guide for your next project task](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-overview.md).
* [Choose a recovery action when an agent gets off track](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track.md).
