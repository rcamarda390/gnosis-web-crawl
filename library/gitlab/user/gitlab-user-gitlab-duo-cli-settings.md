---
title: "GitLab Duo CLI settings"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/settings
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo CLI settings."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-settings-2.md
---

# GitLab Duo CLI settings

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/settings · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo CLI settings.

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

You can change how the GitLab Duo CLI behaves in the following ways:

- In the settings panel, from interactive mode.
- In the settings file, which stores your settings panel choices. You can also edit the file directly.
- With a managed settings file, which system administrators deploy to enforce settings.

## Settings panel

- Settings panel [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.90.0) in GitLab Duo CLI 8.90.0, during the GitLab 19.0 release.
- Setting to display work items in new sessions [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.11.0) in GitLab Duo CLI 9.11.0, during
the GitLab 19.4 release.
- Setting to adjust theme [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.11.0) in GitLab Duo CLI 9.11.0, during the GitLab 19.4 release.
- Setting to run suggested prompts as /goal sessions [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.24.0) in GitLab Duo CLI 9.24.0, during the GitLab 19.5 release.
- Setting to choose the default mode [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.33.0) in GitLab Duo CLI 9.33.0, during the GitLab 19.6 release.

To change a setting:

1. In interactive mode, type /settings and press <kbd>Enter</kbd>.
1. Use the arrow keys to navigate the list of settings.
1. To change the selected setting, press <kbd>Enter</kbd> or <kbd>Space</kbd>.
1. To close the panel, press <kbd>Escape</kbd>.

Changes persist across sessions in the settings file.
If your organization enforces a setting, the panel shows Set by your organization and you can't
change it.

The following settings are available:

## Settings panel (cont. 1)

| Setting                  | Description                                                                                       |
|--------------------------|---------------------------------------------------------------------------------------------------|
| Telemetry            | Send anonymous usage data to improve GitLab Duo.                                                  |
| Notifications        | Control [system notifications](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use.md) (auto or disabled).                     |
| Show work items on session start | Display your open work items when you start a new session. |
| Run suggested prompts as /goal sessions | Run suggested prompts as /goal sessions instead of plain chat messages. A restart is required for changes to take effect. |
| Theme        | Change the theme setting. Options include auto, dark, light, dark high contrast, and light high contrast. |
| Default mode | Set the [mode](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use.md) that new sessions start in. Options are build (default), plan, and auto. |

## Settings file

- [Introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.26.0) in GitLab Duo CLI 9.26.0, during the GitLab 19.5 release.

The GitLab Duo CLI stores the settings you change in the /settings panel in a settings file.
You can also edit the file directly, or create it in advance, for example in a container image.

The GitLab Duo CLI reads the file when it starts.
Changes you make to the file apply the next time you start the GitLab Duo CLI.

## File location

The file location depends on your operating system:

| Operating system | Path                                 |
|------------------|--------------------------------------|
| Linux and macOS  | ~/.gitlab/duo/settings.json        |
| Windows          | %APPDATA%\GitLab\duo\settings.json |

If you have set XDG_CONFIG_HOME, the file is $XDG_CONFIG_HOME/gitlab/duo/settings.json.

The GitLab Duo CLI creates the file the first time you change a setting in the /settings panel.
