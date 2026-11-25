---
title: "Save, sync, and query session history: Share a session"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/sessions/session-history.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Save, sync, and query session history: Share a session."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-session-history.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-session-history-3.md
---

# Save, sync, and query session history

> Source: https://code.visualstudio.com/docs/agents/run/sessions/session-history.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Save, sync, and query session history: Share a session.

## Share a session

Sessions are not shared by default. On GitHub.com, you can share a synced session for view-only access to anyone who has access to the repository:

1. Open the Agents tab on GitHub.com.
1. Select a session and open Sharing settings from the ... menu.
1. Enable sharing to give repository collaborators view-only access.

Recipients can view the session's prompts, responses, and file changes, but cannot steer or modify the session. Shared sessions are not indexed for other users' session queries.

## Session sync status

The session sync status appears in the Copilot status bar in the Chat view. It shows the current state of cloud sync:

| State | Description |
|-------|-------------|
| Not enabled | Session-history sync is off. This does not delete previously synced data. |
| Enabled | Sessions are syncing to your GitHub account. |
| N sessions synced | Shows how many sessions have been uploaded. Select to view sessions on GitHub.com. |
| Syncing N sessions | Upload is in progress. |
| Disabled by policy | Your organization's policy prevents session sync. |
| Sync error | Something went wrong during the last sync. Try again later. |

## Privacy and data control

* Sessions are private to you by default. Synced sessions are tied to your personal GitHub account and are accessible only to you unless you explicitly share them.
* Before syncing, VS Code filters detected secrets by matching known patterns and secret values. This can redact tokens, API keys, and credentials, but it might not detect every secret.
* You can turn off sync at any time by setting setting(chat.sessionSync.enabled) to false. Existing synced sessions remain on GitHub.com until you delete them.

> [!IMPORTANT]
> Avoid including secrets in prompts and tool output, and review session contents before sharing. Do not rely on secret filtering to remove every sensitive value.

## Delete synced sessions

To delete synced session data, run the Delete Session Sync Data command (github.copilot.sessionSync.deleteSessions) from the Command Palette. The command shows a picker where you select which sessions to remove. After selecting sessions, you choose the deletion scope:

* Delete from local and cloud: removes session data from your machine and from GitHub.com. This action cannot be undone.
* Delete from cloud only: removes session data from GitHub.com but keeps local data intact.

You can also hide or delete individual synced sessions from the Agents tab on GitHub.com. Hiding a session removes it from your session index so it no longer appears in query results.

> [!NOTE]
> The Delete Session Sync Data command requires session sync to be enabled. If sync is off or disabled by policy, manage previously synced sessions from the Agents tab on GitHub.com instead.

## Query session history with Chronicle

Use Chronicle commands or natural-language questions to search past sessions, generate standup reports, and get personalized usage tips.

## Chronicle commands

Enter these commands in the chat input:

| Command | Description |
|---------|-------------|
| /chronicle:standup | Summarize recent coding sessions into a standup report, grouped by branch and repository. Covers the last 24 hours by default. |
| /chronicle:tips | Analyze recent session history and suggest ways to use Copilot more effectively. |
| /chronicle:cost-tips | Identify opportunities to reduce token usage and Copilot cost. |
| /chronicle:search <query> | Search sessions by keyword, file path, or pull request or issue reference. |
| /chronicle:reindex | Rebuild the local session index and sync session data when session sync is enabled. |

## Ask questions about session history

Ask free-form questions such as "What files did I edit yesterday?" or "Have I worked on anything related to the payments API?" Copilot uses semantic understanding to find relevant sessions. Use /chronicle:search when you want a direct content search.
