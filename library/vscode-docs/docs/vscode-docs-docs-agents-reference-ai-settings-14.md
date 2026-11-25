---
title: "AI settings reference: Session experience (cont. 5)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Session experience (cont. 5)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-13.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-15.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Session experience (cont. 5).

## Session experience (cont. 5)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.experimental.agentsWindowPRComments) feature(agents-window-pr-comments)<br/>Show Add PR Comment when you [add range comments while reviewing agent changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md). | false |
| setting(sessions.useWorktree) _(Insiders)_<br/>Control whether New Worktree is selected when no previous code-isolation choice has been saved. After you start a session, the saved choice applies across workspaces instead. | true |
| setting(chat.automations.enabled)<br/>Show [Automations](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md) in the Agents window and dispatch local scheduled tasks. Turning this off hides entry points and stops local dispatch, not active triggers on GitHub. | true |
| setting(chat.automations.cloud.enabled) feature(cloud-automations)<br/>Manage [cloud automations](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md) in eligible private GitHub repositories. Turning this off hides cloud controls but doesn't stop existing GitHub schedules or event triggers. | true |
| setting(chat.agentHost.remoteConnections) _(Preview)_<br/>Choose the method for [enabling remote access to this machine](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md): devTunnel or githubEnvironment. Selecting a method in Remote Connections starts sharing. Off stops sharing without changing the preference. Editing this setting directly stops sharing. | "devTunnel" |
| setting(chat.agentHost.githubEnvironments.enabled) feature(github-environments)<br/>Allow sharing this machine as a [GitHub environment](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md), and discovering and connecting to other registered machines. Subject to rollout and organization policy. | true |

## Session experience (cont. 6)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.workspaceRemoteAgentHosts) _(Experimental)_<br/>Configure WebSocket Agent Hosts for the Chat view with an address, name, and optional connectionToken. Requires a trusted workspace. Connected hosts receive your GitHub credentials, so configure only hosts you trust and keep tokens private. | [] |
| setting(chat.remoteAgentHostsAutoConnect) _(Experimental)_<br/>Automatically connect to eligible remote hosts. For [GitHub environments](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) in the installed Agents window, first connect explicitly. Reconnection is scoped to the profile and account. Explicit disconnect suppresses it until you connect manually. | true |
| setting(github.copilot.chat.localIndex.enabled)<br/>Enable local session tracking for [session insights](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-session-history.md) and /chronicle commands. | true |
| setting(chat.sessionSync.enabled) _(Experimental)_<br/>Sync [session history](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-session-history.md) to GitHub.com for cross-device access. Requires setting(github.copilot.chat.localIndex.enabled). Set a preference explicitly and check the [sync status](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-session-history.md). | false |
| setting(chat.sessionSync.excludeRepositories) _(Experimental)_<br/>Repository patterns to exclude from [session sync](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-session-history.md). Use exact owner/repo names or glob patterns like my-org/*. Matching sessions are not uploaded by session sync. | [] |
