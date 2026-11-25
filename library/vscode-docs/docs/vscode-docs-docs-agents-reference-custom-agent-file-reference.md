---
title: "Custom agent file reference"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom agent file reference."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference-2.md
---

# Custom agent file reference

> Source: https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom agent file reference.

This article describes custom agent file locations, syntax, frontmatter fields, and harness-specific configuration in VS Code. For a step-by-step creation and verification workflow, see [Create and use custom agents](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md).

## File structure

A custom agent file contains an optional YAML header, enclosed by --- delimiters, followed by a Markdown body with the agent's instructions:

```markdown
---
name: Reviewer
description: Review changes without editing files
tools: ['read', 'search']
---
Review the supplied changes for correctness and missing tests.
Report actionable findings with file references. Do not edit files.
```

The fields below describe the VS Code format. Files in .claude/agents use the Claude agent format.

## Custom agent file locations

You can define custom agents for a specific workspace or at the user level, where they are available across your workspaces. Select the intended harness before you create an agent so the Agent Customizations editor stores it in a supported location.

| Scope | Default file location | File format |
|-------|-----------------------|-------------|
| Workspace | .github/agents folder | .agent.md or .md files |
| Workspace (Claude format) | .claude/agents folder | .md files in the Claude agent format |
| User (Copilot) | ~/.copilot/agents folder | .agent.md or .md files |
| User (Anthropic Claude) | ~/.claude/agents folder | .md files in the Claude agent format |

To create a user-level custom agent, use the Agent Customizations editor or the Chat: New Custom Agent command. Store the file in a supported folder on the machine where the selected harness runs.

In a monorepo, enable setting(chat.useCustomizationsInParentRepositories) to discover custom agents from the parent repository root. Learn more about [parent repository discovery](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md).

## Local harness locations and migration

feature(local-harness)

The Local harness feature(local-harness) stores user-level custom agents in VS Code profile storage, separate from harness user folders such as ~/.copilot/agents and ~/.claude/agents. To reuse profile-based agents with another harness, [move them to that harness's user folder](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).

Prefer native harness folders, such as .github/agents and ~/.copilot/agents, over custom search locations. The setting(chat.agentFilesLocations) setting remains supported and is not deprecated. The editor forwards agents from additional configured locations to Agent Host harnesses, including Copilot, for compatibility with existing editor workflows. The older chat.modeFilesLocations setting is deprecated.

Custom locations are not recommended for Copilot workflows because GitHub Copilot CLI and the GitHub Copilot app do not inherit editor location settings. To use agents across Copilot clients, [move them to native harness locations](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).

Custom agents were previously known as custom chat modes. If you have .chatmode.md files, rename them to .agent.md and place them in a supported custom agent location.

If an agent has hooks in its frontmatter, review the [agent-scoped hook contract](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md). VS Code preserves those hooks when converting agents for Copilot, including plugin-provided agents. Keep agent-specific automation scoped to the agent and verify that its hooks run before completing a migration.
