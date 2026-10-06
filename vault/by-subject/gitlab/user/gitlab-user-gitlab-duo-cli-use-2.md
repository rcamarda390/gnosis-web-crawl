---
title: "Use the GitLab Duo CLI: Slash commands (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/use
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Use the GitLab Duo CLI: Slash commands (cont. 1)."
relates_to: ["gitlab-user-gitlab-duo-cli-use", "gitlab-user-gitlab-duo-cli-use-3"]
---

# Use the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/use · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Use the GitLab Duo CLI: Slash commands (cont. 1).

## Slash commands (cont. 1)

| Command     | Description                                          |
|-------------|------------------------------------------------------|
| `/copy`     | Copy the last GitLab Duo response to the clipboard.  |
| `/doctor`   | Show diagnostics for the GitLab Duo CLI environment. |
| `/exit`     | Exit the GitLab Duo CLI.                             |
| `/feedback` | Submit a bug report or feature request.              |
| `/goal`     | Start a session that works toward a goal.            |
| `/help`     | Display a list of available slash commands.          |
| `/mcp`      | View configured MCP servers and their status.        |
| `/model`    | Switch the AI model for the current session.         |
| `/new`      | Start a new chat session.                            |
| `/sessions` | Browse, search, and switch sessions.                 |
| `/settings` | Open the settings panel.                             |
| `/skills`   | List available Agent Skills in the current project.  |

You can also create your own slash commands.
For more information, see [custom slash commands](customize.md#custom-slash-commands).

## Settings

{{< history >}}

- Settings panel [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.90.0) in GitLab Duo CLI 8.90.0, during the GitLab 19.0 release.
- Setting to display work items in new sessions [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.11.0) in GitLab Duo CLI 9.11.0, during
the GitLab 19.4 release.
- Setting to adjust theme [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.11.0) in GitLab Duo CLI 9.11.0, during the GitLab 19.4 release.
- Setting to run suggested prompts as `/goal` sessions [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.24.0) in GitLab Duo CLI 9.24.0, during the GitLab 19.5 release.

{{< /history >}}

To change a setting:

1. In interactive mode, type `/settings` and press <kbd>Enter</kbd>.
1. Use the arrow keys to navigate the list of settings.
1. To change the selected setting, press <kbd>Enter</kbd> or <kbd>Space</kbd>.
1. To close the panel, press <kbd>Escape</kbd>.

Changes persist across sessions.
If your organization enforces a setting, the panel shows **Set by your organization** and you can't
change it.
For more information, see [managed settings file](_index.md#managed-settings-file).

The following settings are available:

## Settings (cont. 1)

| Setting                  | Description                                                                                       |
|--------------------------|---------------------------------------------------------------------------------------------------|
| **Telemetry**            | Send anonymous usage data to improve GitLab Duo.                                                  |
| **Enable global skills** | (Experimental) Discover [user-level Agent Skills](../duo_agent_platform/customize/agent_skills.md#create-user-level-skills) from `~/.agents/skills/` and `~/.gitlab/duo/skills/`. A restart is required for changes to take effect. |
| **Notifications**        | Control [system notifications](#system-notifications) (`auto` or `disabled`).                     |
| **Show work items on session start** | Display your open work items when you start a new session. |
| **Run suggested prompts as /goal sessions** | Run suggested prompts as `/goal` sessions instead of plain chat messages. A restart is required for changes to take effect. |
| **Theme**        | Change the theme setting. Options include `auto`, `dark`, `light`, `dark high contrast`, and `light high contrast`. |
