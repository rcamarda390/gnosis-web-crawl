---
title: "Manage agent sessions in VS Code: Run multiple chats in a session"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage agent sessions in VS Code: Run multiple chats in a session."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions-5.md
---

# Manage agent sessions in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage agent sessions in VS Code: Run multiple chats in a session.

## Run multiple chats in a session

A nested session is a separate, interactive conversation grouped under an existing session. It starts blank, without the other chats' history. By default, it uses the parent's harness and host. The harness must support multiple chats, and the parent session must not be archived.

With a harness that provides [session-management tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md), ask the agent to start a separate chat within the ongoing session. This works in both the Chat view and the Agents window. For example:

```prompt
Start a separate chat within this session to review the authentication flow. Reuse the current workspace and do not modify files.
```

Alternatively, use the controls in the Agents window:

1. Hover over the parent session and select + (New Nested Session), use its context menu, or press kb(sessions.chatCompositeBar.addChat) while the session has focus.

1. If mixed-harness chats are enabled, select a harness from the picker above the input. Choose the harness before the working folder, because the available workspace options depend on the harness.

1. Choose the working folder above the input:

    * Keep the preselected folder to share the parent's folder or worktree.
    * Select a recent folder or Open Folder... to use another folder.
    * Select No Workspace for a separate temporary folder. This is preselected for quick chats. Temporary files aren't shared between workspace-less chats.

    Harnesses supporting only one folder limit the choice to the parent's folder, or No Workspace for a quick chat.

1. For a Git folder, select Branch to work directly in the folder, or New Worktree and a base branch to isolate changes. Plain folders and No Workspace don't offer these controls.

1. Enter a prompt and press kbstyle(Enter). The nested session appears beneath its parent in the list.

## Run multiple chats in a session (cont. 1)

Each chat has its own title, history, and agent or model selection. For a hands-on workflow with isolated changes, follow [Delegate two tasks without mixing their changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks.md).

#### Use different harnesses in a session

feature(mixed-harness-chats)

Enable setting(chat.agentHost.multipleChatProviders.enabled) (off by default) to keep related chats together while using different harnesses in the Agents window. For example, implement a change in a Copilot chat and review it in a Claude chat within the same session.

Choose the harness in the new nested session's picker before sending the first prompt. Available harnesses depend on their [setup requirements and organization policies](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

Each chat uses its own harness's model options and permission controls. Changing one chat's model or permissions doesn't change the other chats. Each chat retains its harness, model, and permission settings after restarting VS Code.
