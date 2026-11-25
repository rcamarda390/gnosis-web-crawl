---
title: "Save, sync, and query session history"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/sessions/session-history.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Save, sync, and query session history."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-session-history-2.md
---

# Save, sync, and query session history

> Source: https://code.visualstudio.com/docs/agents/run/sessions/session-history.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Save, sync, and query session history.

Keep a copy of an agent conversation, find earlier work, or share results with collaborators. Export or copy a conversation for a standalone record, or use session-history tracking and sync to search across your work.

VS Code maintains a searchable history of your Copilot harness sessions. Session sync (Experimental) can upload local session history to your GitHub account for cross-device access and sharing. With sync enabled, you can query work from VS Code, Copilot CLI, code review, and the GitHub Copilot app.

Synced sessions are private unless you explicitly share them. To resume a task rather than search its history, see [Find and resume a session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Try it">
Launch a chat prompt that summarizes your recent coding sessions into a standup report.

* [Open in VS Code](vscode://GitHub.Copilot-Chat/chat?agent=agent%26prompt=%2Fchronicle%3Astandup)

</div>

## Export or copy a conversation

Exporting and copying create standalone records. These actions are separate from uploading session history with sync.

### Export a chat session as a JSON file

To save all prompts and responses from a conversation:

1. Open the session in the Chat view.
1. Run Chat: Export Chat... from the Command Palette (kb(workbench.action.showCommands)).
1. Choose where to save the JSON file.

### Copy chat messages as Markdown

Right-click a message or the chat background in the Chat view and choose:

* Copy: Copy an individual prompt or response, including its text, thinking steps, and tool calls.
* Copy All: Copy the entire conversation, including prompts, responses, thinking steps, and tool calls.
* Copy Final Response: Copy only the final Markdown section after the last tool call, without intermediate steps.

> [!IMPORTANT]
> Review exported files and copied messages before sharing. They can contain sensitive prompts, responses, or tool output.

## Enable or disable session sync (Experimental)

Check the session sync status to see whether sync is enabled. Use setting(chat.sessionSync.enabled) to set your preference:

* To sync session history, set setting(chat.sessionSync.enabled) to true. Local session tracking must also be enabled with setting(github.copilot.chat.localIndex.enabled).
* To turn off session-history sync, set setting(chat.sessionSync.enabled) to false. You can keep local session tracking enabled. Turning off sync does not delete data already synced to GitHub.com; see Delete synced sessions.

Review what gets tracked and the privacy controls before turning on sync. If your organization disables sync by policy, you cannot override that restriction.

> [!NOTE]
> Session-history sync is separate from the prompts and context sent to a model during an agent session. Turning off sync does not stop those model requests.

## Exclude repositories from sync

Use setting(chat.sessionSync.excludeRepositories) to prevent sessions in specific repositories from syncing to the cloud. The setting accepts exact owner/repo names or glob patterns:

```json
"chat.sessionSync.excludeRepositories": [
    "my-org/private-repo",
    "my-org/secret-*"
]
```

Sessions from matching repositories are not uploaded by session sync.

## Enterprise policy

For Copilot Business and Copilot Enterprise users, two policies control session sync:

* GitHub.com enterprise policy ("Store local sessions in the Cloud"): enterprise and organization owners configure this on GitHub.com to enable or disable cloud sync for their users.
* VS Code group policy (CopilotSessionSync): when disabled, the setting(chat.sessionSync.enabled) setting is forced to false and sessions stay local only.

> [!IMPORTANT]
> Enabling the policy does not give administrators access to your session data. Synced sessions are tied to your personal account and are accessible only to you by default.

When disabled by policy, the session sync status shows Disabled by policy and users cannot override the setting.
