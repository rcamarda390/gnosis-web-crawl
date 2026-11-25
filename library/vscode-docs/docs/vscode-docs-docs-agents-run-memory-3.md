---
title: "Use memory with agents in VS Code: Memory scopes"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/memory.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use memory with agents in VS Code: Memory scopes."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-memory.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-memory-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-memory-4.md
---

# Use memory with agents in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/memory.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use memory with agents in VS Code: Memory scopes.

## Memory scopes

Each scope serves a different purpose, depending on how long the information should persist and where it applies.

| Scope | Path | Persists across sessions | Persists across workspaces | Use for |
|---|---|---|---|---|
| User | /memories/ | Yes | Yes | Preferences, patterns, frequently used commands |
| Repository | /memories/repo/ | Yes | No (workspace-scoped) | Codebase conventions, project structure, build commands |
| Session | /memories/session/ | No (current conversation only) | No | Task-specific context, in-progress plans |

#### Memory or shared project guidance

The memory files in this section are stored locally. Use them for personal preferences, temporary task context, or emerging project knowledge that your team hasn't reviewed. Repository memory files are associated with the current workspace, but aren't shared project files.

Put reviewed architecture decisions, commands, conventions, and workflows that contributors depend on in source-controlled project documentation or [custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md). This makes the guidance available for your team's normal review and maintenance process.

When repository memory becomes stable and useful to the team:

1. Verify the information against the repository's code and configuration.
1. Move it to the appropriate project document or instructions file.
1. Review the change through your repository's normal process.
1. Update or remove the local memory to avoid stale or conflicting copies.

For a workflow that creates, verifies, and shares project instructions, see [Configure AI for your codebase](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide.md).

#### User memory

Local user memory persists across all workspaces and conversations. The first 200 lines are automatically loaded into the agent's context at the start of every session. Use user memory for general preferences and insights that apply regardless of which project you're working in.

## Memory scopes (cont. 1)

For example, ask the agent to remember a coding preference:

```prompt
Remember that I prefer a short summary before detailed code examples
```

In a later conversation, even in a different workspace, the agent recalls this preference and applies it to the response.

#### Repository memory

Repository memory is scoped to the current workspace and persists across conversations in that workspace. Use repository memory for facts about a specific codebase, such as architecture decisions, naming conventions, or build commands.

For example:

```prompt
Remember that the legacy API routes in this workspace use the repository pattern for data access
```

Repository memory files are stored locally on your machine.

#### Session memory

Session memory is available only in the current conversation. Use session memory for temporary working notes or task-specific context that the agent tracks while working through a multi-step task.

The Plan agent uses session memory to persist its implementation plans in a plan.md file. This plan is available in the current conversation and can be viewed with the Chat: Show Memory Files command. Learn more about [planning with agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning.md).

## Store and retrieve memories

To store a memory, ask the agent to remember something in natural language. The agent determines the appropriate scope and creates or updates the corresponding memory file.

```prompt
Remember that I prefer concise commit message subjects
```

To retrieve a memory, ask about it in a new conversation. The agent checks its memory files and recalls the relevant information.

```prompt
What are our commit message conventions?
```

Memory file references in the agent's chat responses are clickable, so you can view the contents of the memory file directly.
