---
title: "AI settings reference: Session experience (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Session experience (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-11.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-13.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Session experience (cont. 1).

## Session experience (cont. 1)

| Setting and Description | Default |
|------------------------|---------------|
| setting(sessions.list.inboxEnabled) feature(sessions-list-inbox)<br/>Show the [Inbox mode](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions.md) toggle in the sessions list. Turning off the toggle restores the previous grouping. Disabling this setting also exits Inbox mode. | false |
| setting(sessions.list.inboxAutoAdvance) feature(sessions-list-inbox)<br/>Choose where focus moves after replying or explicitly approving a tool request in an Inbox conversation. Values are auto, on, off, and newSession. See [Inbox navigation behavior](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions.md), including screen reader defaults. | "auto" |
| setting(sessions.list.inlineActions) feature(sessions-list-inline-actions)<br/>Show [Fix Checks and Address Comments actions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions.md) beneath eligible sessions and chats in the Agents window. Actions run in the background without opening the chat or changing permissions. | false |
| setting(chat.agentSessions.sessionStorageCleanupSuggestion.enabled) _(Experimental)_<br/>Show [worktree cleanup suggestions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md) in the Agents window when inactive worktrees use at least 5 GiB, 20 worktrees qualify, or a local worktree's disk is low on space. Doesn't show suggestions in the regular editor window or monitor remote free disk space. | true |
| setting(chat.agentSessions.autoMarkAsDoneMergedSessionsAfterDays) feature(automatic-session-cleanup)<br/>Control the number of inactive days before an eligible session with a merged pull request is [automatically marked as done](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md). Set to 0 to disable automatic cleanup. The recommended value is 15. | 0 |

## Session experience (cont. 2)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.agentSessions.autoDeleteMarkedAsDoneMergedSessionsAfterDays) feature(automatic-session-cleanup)<br/>Control the number of days after an eligible session is automatically marked as done before it is permanently deleted. Sessions that you mark as done manually aren't deleted automatically. Set to 0 to disable permanent deletion. The recommended value is 15. | 0 |
| setting(sessions.showChatTabs) _(Preview)_<br/>Show each chat as a tab with multiple, or show only the active chat as the session view with single. | "multiple" |
| setting(chat.agentHost.multipleChatProviders.enabled) feature(mixed-harness-chats)<br/>[Use different harnesses for chats in one session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) in the Agents window, with each chat's own model and permission settings. | false |
| setting(chat.agentHost.moveChats.enabled) _(Experimental)_<br/>[Move chats between sessions or into a new session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions.md) in the Agents window. Moving between harnesses also requires setting(chat.agentHost.multipleChatProviders.enabled). | true (Insiders)<br/>false (Stable) |
| setting(sessions.chat.compareAgents.enabled)<br/>Enable [model comparison](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-compare-models.md) for eligible new sessions in the Agents window. Run the same prompt with multiple models in independent chats or isolated worktrees. | true |
| setting(sessions.chat.compareAgents.tools.enabled) feature(agent-driven-model-comparisons)<br/>Allow agents to [launch model comparisons and read their results](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-compare-models.md). Requires setting(sessions.chat.compareAgents.enabled). Disabling this setting doesn't affect manual comparisons. | false |
