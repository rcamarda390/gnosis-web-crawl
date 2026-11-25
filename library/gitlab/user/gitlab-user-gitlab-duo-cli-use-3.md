---
title: "Use the GitLab Duo CLI: Slash commands (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/use
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Use the GitLab Duo CLI: Slash commands (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use-2.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use-4.md
---

# Use the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/use · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the GitLab Duo CLI: Slash commands (cont. 1).

## Slash commands (cont. 1)

The following slash commands are available:

| Command     | Description                                          |
|-------------|------------------------------------------------------|
| /compact  | Compress the conversation history to save context space. |
| /copy     | Copy the last GitLab Duo response to the clipboard.  |
| /doctor   | Show diagnostics for the GitLab Duo CLI environment. |
| /exit     | Exit the GitLab Duo CLI.                             |
| /export   | Export the session as a portable JSON bundle.        |
| /feedback | Submit a bug report or feature request.              |
| /goal     | Start a session that works toward a goal. Requires GitLab 19.3 or later. |
| /help     | Display available shortcuts, modes, and slash commands. |
| /mcp      | View configured MCP servers and their status.        |
| /model    | Switch the AI model for the current session.         |
| /new      | Start a new chat session.                            |
| /review   | Review your changes with the code review subagent.   |
| /sessions | Browse, search, and switch sessions.                 |
| /settings | Open the settings panel.                             |
| /skills   | List available Agent Skills in the current project.  |
| /whatsnew | Show recent changes to the GitLab Duo CLI.           |

To close a panel or dialog that a slash command opens, press <kbd>Escape</kbd>.

You can also create your own slash commands.
For more information, see [custom slash commands](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize.md).

## Settings

To view and change settings, type /settings in interactive mode.
For more information, see [GitLab Duo CLI settings](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-settings.md).

## System notifications

- System notifications [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.105.0) in GitLab Duo CLI 8.105.0, during the GitLab 19.1 release.

The GitLab Duo CLI can send a system notification when a session needs your attention
(for example, when it finishes a task or requires a tool approval) while the terminal window
is not focused.

Notifications are controlled by the Notifications setting in the [settings panel](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-settings.md):

- auto (default): Send a system notification when the terminal is unfocused.
- disabled: Never send system notifications.

## Tool approvals

- Approve tool for session option [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/work_items/2129) in GitLab 19.0.
  - Introduced in [GitLab Duo CLI](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.80.0) 8.80.0.
- Pattern-based tool approval [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/21850) in GitLab 19.1.
  - Introduced in [GitLab Duo CLI](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.101.0) 8.101.0.
- Pattern-based tool approval [removed](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/merge_requests/3699) on July 10, 2026.
  - Removed in [GitLab Duo CLI](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.3.0) 9.3.0.

When GitLab Duo needs to use a tool, it prompts you to approve before it begins. For example, when
it needs to read a file or run a command.

Your options are:

- Approve: GitLab Duo can use the tool once.
- Approve for session: GitLab Duo can use the tool with these arguments for the remainder of the
  session. Different arguments require additional approval.
- Deny: GitLab Duo cannot use the tool.

> [!note]
> To use the Approve for session option,
> your administrator must turn it on for your group or instance.
> For more information, see [tool approvals](by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md).
