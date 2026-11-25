---
title: "AI settings reference: Session experience (cont. 3)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Session experience (cont. 3)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-12.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-14.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Session experience (cont. 3).

## Session experience (cont. 3)

| Setting and Description | Default |
|------------------------|---------------|
| setting(sessions.chat.unifiedWorkspacePicker.enabled)<br/>Use the unified workspace picker in the Agents window to search local, GitHub, and remote workspaces and, when supported, start a session without a workspace. | true |
| setting(sessions.chat.experimental.environmentPicker)<br/>Show a separate Environment picker for new sessions in the Agents window. Requires the unified workspace picker. When off, environment choices remain in the workspace and harness pickers. | true |
| setting(sessions.chat.experimental.environmentPickerManageRemotes) _(Experimental)_<br/>Enable [remote environment management](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) and its picker visibility preferences. Requires the Environment picker and setting(chat.remoteAgentHostsEnabled). Turning this off ignores saved visibility preferences without deleting them. | true |
| setting(sessions.chat.experimental.welcomePhrases) _(Experimental)_<br/>Show rotating welcome phrases above the new-session composer in the Agents window. | false |
| setting(sessions.chat.experimental.welcomeName) _(Experimental)_<br/>Set the name in new-session welcome messages. Leave empty to use the first name from the signed-in GitHub profile when available. | "" |
| setting(sessions.chat.experimental.welcomeMessages) _(Experimental)_<br/>Add custom welcome phrases to the defaults with append, or use only custom phrases with replace. Use {name} to position the welcome name in a phrase. | {"mode": "append", "phrases": []} |
| setting(chat.editMode.hidden) <br/>Restore the deprecated Edit mode for multi-file code edits. | true |
| setting(chat.agentsControl.enabled) _(Experimental)_<br/>Enable the [session status indicator](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) in the command center. Shows unread and in-progress session badges. | true |

## Session experience (cont. 4)

| Setting and Description | Default |
|------------------------|---------------|
| setting(sessions.showApplicationBadge) _(Preview)_<br/>Show the number of unarchived sessions that need attention on the [application icon](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration.md). | true (Insiders)<br/>false (Stable) |
| setting(chat.agentSessions.appearanceTools.enabled)<br/>Enable the agent tools and built-in skill for [generating and setting chat backgrounds](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md) in the Agents window. Disabling the setting doesn't remove existing backgrounds or affect manual background controls. | true |
| setting(chat.agentSessions.preferredDarkBackgroundImageLayout) _(Experimental)_<br/>Control the [chat background image layout](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md) in the Agents window when using a dark color theme. | "repeat" |
| setting(chat.agentSessions.preferredLightBackgroundImageLayout) _(Experimental)_<br/>Control the [chat background image layout](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md) in the Agents window when using a light color theme. | "repeat" |
| setting(chat.unifiedAgentsBar.enabled) _(Experimental)_<br/>Replace the command center search box with a unified chat and search control. | false |
| setting(sessions.editor.wordWrap) _(Experimental)_<br/>Control [how code editors in the Agents window wrap long lines](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration.md). Values are off, on, and inherit. | "inherit" |
| setting(sessions.diffEditor.wordWrap) _(Experimental)_<br/>Control [how diff editors in the Changes view wrap long lines](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md). Values are off, on, and inherit. | "inherit" |
