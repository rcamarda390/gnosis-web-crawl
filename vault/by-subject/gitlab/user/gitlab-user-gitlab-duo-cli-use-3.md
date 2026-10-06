---
title: "Use the GitLab Duo CLI: System notifications"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/use
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Use the GitLab Duo CLI: System notifications."
relates_to: ["gitlab-user-gitlab-duo-cli-use", "gitlab-user-gitlab-duo-cli-use-2", "gitlab-user-gitlab-duo-cli-use-4"]
---

# Use the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/use · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Use the GitLab Duo CLI: System notifications.

## System notifications

{{< history >}}

- System notifications [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.105.0) in GitLab Duo CLI 8.105.0, during the GitLab 19.1 release.

{{< /history >}}

The GitLab Duo CLI can send a system notification when a session needs your attention
(for example, when it finishes a task or requires a tool approval) while the terminal window
is not focused.

Notifications are controlled by the **Notifications** setting in the [settings panel](#settings):

- `auto` (default): Send a system notification when the terminal is unfocused.
- `disabled`: Never send system notifications.

## Tool approvals

{{< history >}}

- Approve tool for session option [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/work_items/2129) in GitLab 19.0.
  - Introduced in [GitLab Duo CLI](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.80.0) 8.80.0.
- Pattern-based tool approval [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/21850) in GitLab 19.1.
  - Introduced in [GitLab Duo CLI](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.101.0) 8.101.0.
- Pattern-based tool approval [removed](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/merge_requests/3699) on July 10, 2026.
  - Removed in [GitLab Duo CLI](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.3.0) 9.3.0.

{{< /history >}}

When GitLab Duo needs to use a tool, it prompts you to approve before it begins. For example, when
it needs to read a file or run a command.

Your options are:

- **Approve**: GitLab Duo can use the tool once.
- **Approve for session**: GitLab Duo can use the tool with these arguments for the remainder of the
  session. Different arguments require additional approval.
- **Deny**: GitLab Duo cannot use the tool.

> [!note]
> To use the **Approve for session** option,
> your administrator must turn it on for your group or instance.
> For more information, see [tool approvals](../gitlab_duo_chat/agentic_chat.md#tool-approvals).

## Auto mode

{{< details >}}

- Tier: Premium, Ultimate
- Offering: GitLab.com
- Status: Beta

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/618088) in GitLab 19.5 as a [beta](../../policy/development_stages_support.md#beta) with a [feature flag](../../administration/feature_flags/_index.md) named `duo_auto_mode`. Disabled by default.
  - Introduced in [GitLab Duo CLI](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.22.0) 9.22.0.
- [Enabled on GitLab.com](https://gitlab.com/gitlab-org/gitlab/-/work_items/629172) in GitLab 19.5.

{{< /history >}}

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

In auto mode, GitLab Duo uses tools without asking for approval.
Where your settings allow it, GitLab Duo can perform the following actions:

- Run any shell command, including commands that delete files or change your system.
- Run `git` commands, including commits and pushes.
- Create or update issues, merge requests, and other GitLab resources.
- Run MCP tools and start flows.

Auto mode does not override [agent tool governance](../ai-governance/tool-governance.md).
Tools set to **Always Deny** stay blocked.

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
> For more information, see [security considerations for editor extensions](../../editor_extensions/security_considerations.md).

#### Turn on auto mode
