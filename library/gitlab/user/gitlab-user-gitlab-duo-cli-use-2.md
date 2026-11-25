---
title: "Use the GitLab Duo CLI: Status bar"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/use
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Use the GitLab Duo CLI: Status bar."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use-3.md
---

# Use the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/use · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the GitLab Duo CLI: Status bar.

## Status bar

The bottom of the screen shows a status bar with:

- The current working directory and Git branch.
- The detected GitLab project and, if one exists, the open merge request for the current branch
  and its pipeline status.
- The progress of a running /goal session.
- The status of configured MCP servers.

## Switch modes

In interactive mode, you can switch the GitLab Duo CLI between modes as you work:

| Mode                 | Permissions | How it works                                                                  |
|----------------------|-------------|-------------------------------------------------------------------------------|
| Build mode (default) | Read-write  | GitLab Duo can execute tasks and make changes to your project.               |
| Plan mode            | Read-only   | GitLab Duo can analyze your project and create plans without making changes. |
| Auto mode            | Read-write  | GitLab Duo can use tools without asking for approval first. For more information, see auto mode. |

For example, start by discussing a problem with GitLab Duo in plan mode. When you're ready, switch
to build mode and instruct GitLab Duo to implement the plan.

The GitLab Duo CLI displays the current mode under the > prompt. To switch between modes, press
<kbd>Tab</kbd>.

## Slash commands

- /exit slash command [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.88.0) in GitLab Duo CLI 8.88.0, during the GitLab 19.0 release.
- /doctor slash command [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.94.0) in GitLab Duo CLI 8.94.0, during the GitLab 19.0 release.
- /skills slash command [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.81.0) in GitLab Duo CLI 8.81.0, during the GitLab 19.0 release.
- /mcp slash command [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.95.0) in GitLab Duo CLI 8.95.0, during the GitLab 19.0 release.
- /goal slash command [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.17.0) in GitLab Duo CLI 9.17.0, during the GitLab 19.4 release, as a [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta).
- /goal slash command [generally available](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.27.0) in GitLab Duo CLI 9.27.0, during the GitLab 19.5 release.
- /compact slash command [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.109.0) in GitLab Duo CLI 8.109.0, during the GitLab 19.2 release.
- /export slash command [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.11.0) in GitLab Duo CLI 9.11.0, during the GitLab 19.4 release.
- /review slash command [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.14.0) in GitLab Duo CLI 9.14.0, during the GitLab 19.4 release.
- /whatsnew slash command [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.20.0) in GitLab Duo CLI 9.20.0, during the GitLab 19.4 release.

In interactive mode, use slash commands to configure the GitLab Duo CLI and perform
actions. Enter a slash command at the prompt and press <kbd>Enter</kbd>.
