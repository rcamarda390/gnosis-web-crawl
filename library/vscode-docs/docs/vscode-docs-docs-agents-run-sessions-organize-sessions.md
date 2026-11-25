---
title: "Organize and triage agent sessions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/sessions/organize-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Organize and triage agent sessions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions-2.md
---

# Organize and triage agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/sessions/organize-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Organize and triage agent sessions.

Keep related agent tasks together and focus on work that needs attention. In the Visual Studio Code Agents window, use groups to organize sessions by project or topic, and Inbox mode to decide what to address next without archiving unfinished work.

This article covers pinning, custom groups, Inbox triage, follow-up actions, and moving conversations between sessions. To locate an earlier conversation, see [Find and resume a session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

## Pin and group sessions

Hover over a session to pin it at the top of the list. Right-click it for additional actions, which depend on its harness and state. Pinning is also available in the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md).

In the Agents window, use Filter Sessions > Grouping to group sessions by workspace or timeframe. Collapse group headers to focus on the projects you're working on. Use Inbox mode instead when you want to prioritize attention across projects.

### Create a custom group

Group related top-level sessions and [quick chats](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md), including work across projects:

1. Right-click a session, quick chat, or empty area of the list and select Create Group.
1. Enter a name and press kbstyle(Enter).
1. Right-click another session and select Add to Group > your group, or Move to Group if it already belongs to one.

You can also drag multiple selected sessions into a group. Create subgroups with Create Subgroup, or drag a group into another group. Drag sessions and group or workspace headers to reorder them, or drop a session on Pinned to pin it.

Hover over a group header to start a session in that group or mark its sessions as done. Custom groups organize top-level sessions, not individual nested sessions.

To distinguish groups visually, [set a custom group icon and color](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration.md).

## Triage sessions with Inbox mode

feature(sessions-list-inbox)

Group sessions by workspace or topic when you want to find a conversation. Use Inbox mode in the Agents window when you want to decide what needs your attention next, such as a question to answer, a result to review, or a pull request to follow up on. It changes how the sessions list is organized without changing your custom groups or archiving sessions.

## Turn on Inbox mode

1. Enable setting(sessions.list.inboxEnabled) in Settings (kb(workbench.action.openSettings)).

1. Turn on the Inbox toggle in the sessions list.

Pinned and Inbox appear above the other categories. Pinned sessions stay in Pinned when acknowledged, held, or snoozed, but still follow the workspace and environment filters.

| Category | What to look for |
|---|---|
| Inbox | Work needing attention, such as questions, approval requests, errors, failing pull request checks, completed responses to review, or pull requests ready to merge. |
| Working | Sessions whose agents are still working. |
| On hold | Sessions you've put on hold or snoozed. |
| Acknowledged | Work whose current activity you've handled without archiving it. Expand this category to find acknowledged sessions. |
| Done or Archived | Archived sessions. The label follows the session archive action's wording. |

For eligible sessions whose provider supports merging, right-click the session and select Merge Pull Request. Review the changes before merging.

## Focus on a workspace or environment

Use the workspace and environment pickers above the list to show matching sessions across every category, including Pinned and On hold. Select All Workspaces and All Environments to clear both filters. Selections persist after reloading the window.

These filters don't change the New Session destination or filter the Automations catalog. An open conversation stays open even if its row is filtered out.
