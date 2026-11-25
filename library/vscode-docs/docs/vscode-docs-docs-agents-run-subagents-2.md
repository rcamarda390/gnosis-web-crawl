---
title: "Use subagents in Visual Studio Code: Delegate a task"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/subagents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use subagents in Visual Studio Code: Delegate a task."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents-3.md
---

# Use subagents in Visual Studio Code

> Source: https://code.visualstudio.com/docs/agents/run/subagents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use subagents in Visual Studio Code: Delegate a task.

## Delegate a task

1. Open your project and [select the Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

1. Ask the main agent to delegate a bounded task. Include the goal, relevant files or context, whether edits are allowed, and the result to return. For example:

    ```prompt
    Use a subagent to investigate authentication in this project.
    Trace how a request is authenticated, without changing files.
    Return the relevant file paths, the authentication flow, and any
    unanswered questions. Use those findings to propose an implementation
    plan in the main chat, but wait for my review before making changes.
    ```

1. Follow the delegated work. Check that the agent actually invoked a subagent rather than only describing what one would do.

1. Review the returned findings and the main agent's proposed next step. Check file references and assumptions before continuing with implementation.

The main agent can also choose to delegate without an explicit request. You describe the work in natural language; you don't need to construct a task tool call yourself.

For a one-off review from different perspectives, ask for separate, bounded investigations:

```prompt
Use two subagents to review the current changes without editing files.
Ask one to check correctness and the other to check test coverage.
Combine their findings, remove duplicates, and prioritize actionable issues.
```

## What you see in chat

Follow subagent activity from the main conversation, then review the result returned to it. If an [approval prompt](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) appears, inspect the proposed action before approving it.

The controls differ between the editor's Chat view and the Agents window:

{% tabs id="subagent-progress" %}
{% tab label="Chat view" %}

## Chat view

Use the subagent indicator in the main conversation to inspect its activity. Select Open Subagent, when available, to open the delegated conversation.

The editor's Sessions view lists nested sessions but doesn't list subagent chats in that hierarchy. Follow the subagent from the conversation where the delegation occurred.

{% /tab %}
{% tab label="Agents window" %}

## Agents window

Select the subagent indicator in the parent chat or Open Subagent to inspect the delegated conversation. You can also find subagent chats in the Chats dropdown. They are hidden from the tab strip by default and persist across window reloads.

<details>
<summary>View the parent and subagent side by side</summary>

Hold kbstyle(Alt) while selecting a subagent in the chat response or Chats dropdown. You can also focus the subagent indicator in the response and press kbstyle(Alt+Enter), or drag it to the center or edge of a chat group.

The background-activities indicator above the chat input opens a picker for running activities. It isn't the draggable subagent indicator in the response.

</details>

{% /tab %}
{% /tabs %}

Subagent chats are read-only views: you inspect the work but don't type requests directly into them. Send follow-up instructions to the main conversation. Read-only describes the viewer, not the subagent's capabilities. If the task permits edits, review the actual file changes and validation results as well as the summary.

To display AI credit usage in subagent indicators and hover details, turn on setting(chat.subagents.showCreditUsage). It is off by default. See [model usage and costs](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md) when deciding whether delegation is worthwhile.
