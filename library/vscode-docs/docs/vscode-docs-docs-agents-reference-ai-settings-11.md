---
title: "AI settings reference: Planning, models, and agent providers"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Planning, models, and agent providers."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-10.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-12.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Planning, models, and agent providers.

## Planning, models, and agent providers

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.planWidget.inlineEditor.enabled) <br/>Use an inline editor inside the plan control to edit plans, instead of opening a separate editor tab. | true |
| setting(chat.planAgent.defaultModel) <br/>Select a default language model for the plan agent. | "Auto (Vendor Default)"|
| setting(github.copilot.chat.implementAgent.model) _(Experimental)_<br/>Select the language model used for the implementation step after planning. | `` |
| setting(github.copilot.chat.planAgent.additionalTools) _(Experimental)_<br/>Give the plan agent access to additional tools during research and planning phases. | [] |
| setting(github.copilot.chat.claudeAgent.enabled) <br/>Enable or disable support for Claude agent sessions powered by Anthropic's Claude Agent SDK, subject to [enterprise-managed restrictions](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md). | true |
| setting(github.copilot.chat.summarizeAgentConversationHistory.enabled) _(Experimental)_<br/>Automatically summarize the agent conversation history when the context window is full. | true |
| setting(github.copilot.chat.virtualTools.threshold) _(Experimental)_<br/>Tool count over which virtual tools should be used. Virtual tools group similar sets of tools together and enable the model to activate them on-demand. Enables you to go beyond the limit of 128 tools for a chat request. | 128 |

## Agent sessions

Use the [session lists](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) to manage local and remote agent sessions, switch between tasks, and track their progress.

## Session experience

| Setting and Description | Default |
|------------------------|---------------|
| setting(workbench.startupEditor) <br/>Set to agentSessionsWelcomePage to show the [sessions welcome page](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) with recent sessions, embedded chat, and quick actions when no editors are restored. | "welcomePage" |
| setting(chat.viewSessions.enabled) <br/>Show the agent sessions list in the Chat view. | true |
| setting(chat.viewSessions.orientation) <br/>Control the layout orientation of the sessions list in the Chat view. | "sideBySide" |
| setting(chat.viewSessions.openChatIn) _(Experimental)_<br/>Choose where selected sessions open in a local Insiders editor window: chatPanel, chatArea, or editorArea. See [chat layout options](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) for requirements. | "chatPanel" |
| setting(chat.agentSessions.showExternal) _(Experimental)_<br/>Control which [sessions from supported external applications](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) appear in the session lists. Values are none, recent, last24Hours, last7Days, and last30Days. Discovery limits still apply. | "last7Days" |
| setting(sessions.drafts.enabled) feature(agents-window-drafts)<br/>Save unsent New Session requests as [drafts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) in the Agents window when you navigate away. Turning this off hides saved drafts without deleting them. | false |
| setting(sessions.sendLater.enabled) feature(agents-window-send-later)<br/>[Schedule requests to send later](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) in the Agents window. Requires Automations and a supported local desktop Agent Host. Turning this off doesn't cancel accepted schedules, which remain manageable in Automations. | false |
