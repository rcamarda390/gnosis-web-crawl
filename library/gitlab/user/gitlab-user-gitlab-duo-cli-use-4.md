---
title: "Use the GitLab Duo CLI: Auto mode"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/use
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Use the GitLab Duo CLI: Auto mode."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use-3.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use-5.md
---

# Use the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/use · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the GitLab Duo CLI: Auto mode.

## Auto mode

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/618088) in GitLab 19.5 with a [feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named duo_auto_mode. Enabled by default.
  - Introduced in [GitLab Duo CLI](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.22.0) 9.22.0.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

In auto mode, GitLab Duo can use tools without asking for approval.
Where your settings allow it, GitLab Duo can perform the following actions:

- Run any shell command, including commands that delete files or change your system.
- Run git commands, including commits and pushes.
- Create or update issues, merge requests, and other GitLab resources.
- Run MCP tools and start flows.

Auto mode does not override [agent tool governance](https://docs.gitlab.com/user/ai-governance/tool-governance.md).
If tool governance for local access is turned on for your top-level group, tools set to
Always deny do not run, and tools set to Always ask still prompt for approval.
For more information, see
[auto mode in the GitLab Duo CLI](https://docs.gitlab.com/user/ai-governance/tool-governance.md#auto-mode-in-the-gitlab-duo-cli).

> [!warning]
> GitLab Duo can make mistakes.
> Any content that GitLab Duo reads, such as files, issues, merge requests, or web pages,
> might contain malicious instructions used for prompt injection.
> To limit the risk:
>
> - Use auto mode only in repositories you trust and on branches you can discard.
> - Do not use auto mode on devices or in shells that contain sensitive credentials.
> - Stay in the session and review all changes before merging.
> - Switch back to build mode when you do not need auto mode.
>
> For more information, see [security considerations for editor extensions](https://docs.gitlab.com/editor_extensions/security_considerations.md).

#### Turn on auto mode

## Auto mode (cont. 1)

The Auto mode setting is off by default.
Auto mode must be turned on for your instance, group, or project before you can use it.
Groups inherit the setting from the instance, and subgroups and projects inherit the setting from their parent group.

Instance:

Prerequisites:

- Administrator access.

To turn on auto mode for an instance:

1. In the upper-right corner, select Admin.
1. In the left sidebar, select GitLab Duo.
1. Select Change configuration.
1. From the Auto mode dropdown list, select one of the following options:
   - On by default: Auto mode is available. Groups and subgroups can turn it off.
   - Off by default: Auto mode is not available. Groups and subgroups can turn it on.
   - Always off: Auto mode is not available. Groups and subgroups cannot turn it on.
1. Select Save changes.

Group:

Prerequisites:

- The Owner role for the group.

To turn on auto mode for a group:

1. In the top bar, select Search or go to and find your group.
1. Select Settings > GitLab Duo.
1. Select Change configuration.
1. From the Auto mode dropdown list, select one of the following options:
   - On by default: Auto mode is available. Subgroups and projects can turn it off.
   - Off by default: Auto mode is not available. Subgroups and projects can turn it on.
   - Always off: Auto mode is not available. Subgroups and projects cannot turn it on.
1. Select Save changes.

Project:

If a parent group has set auto mode to Always off, the project setting is locked and cannot be turned on.

Prerequisites:

- The Maintainer or Owner role for the project.

To turn on auto mode for a project:

1. In the top bar, select Search or go to and find your project.
1. Select Settings > General.
1. Expand GitLab Duo.
1. Turn on the Auto mode toggle.
1. Select Save changes.

#### Use auto mode

Prerequisites:

- GitLab Duo CLI 9.22.0 or later.
- Auto mode turned on for your project.

To use auto mode:
