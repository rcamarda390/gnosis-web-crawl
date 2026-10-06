---
title: "GitLab Duo Agentic Chat: Tool approvals"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo Agentic Chat: Tool approvals."
relates_to: ["gitlab-user-gitlab-duo-chat-agentic-chat", "gitlab-user-gitlab-duo-chat-agentic-chat-7", "gitlab-user-gitlab-duo-chat-agentic-chat-9"]
---

# GitLab Duo Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo Agentic Chat: Tool approvals.

## Tool approvals

{{< history >}}

- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/20519) in GitLab 19.0
  - Introduced in [GitLab for VS Code](https://gitlab.com/gitlab-org/gitlab-vscode-extension/-/releases/v6.72.0) 6.72.0
  - Introduced in [GitLab Duo plugin for JetBrains IDEs](https://gitlab.com/gitlab-org/editor-extensions/gitlab-jetbrains-plugin/-/releases/v3.33.0) 3.33.0
  - Introduced in [GitLab Duo CLI](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.80.0) 8.80.0.
- Pattern-based tool approval [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/21850) in GitLab 19.1
  - Introduced in [GitLab for VS Code](https://gitlab.com/gitlab-org/gitlab-vscode-extension/-/releases/v6.83.2) 6.83.2.
  - Introduced in [GitLab Duo plugin for JetBrains IDEs](https://gitlab.com/gitlab-org/editor-extensions/gitlab-jetbrains-plugin/-/releases/v3.38.0) 3.38.0.
  - Introduced in [GitLab Duo CLI](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.101.0) 8.101.0.
- Pattern-based tool approval [removed](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/merge_requests/3699) on July 10, 2026.
  - Removed in [GitLab for VS Code](https://gitlab.com/gitlab-org/gitlab-vscode-extension/-/releases/v6.85.3) 6.85.3.
  - Removed in [GitLab Duo plugin for JetBrains IDEs](https://gitlab.com/gitlab-org/editor-extensions/gitlab-jetbrains-plugin/-/releases/v3.43.0) 3.43.0.
  - Removed in [GitLab Duo CLI](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.3.0) 9.3.0.

{{< /history >}}

Before Agentic Chat can use a tool on your behalf, it requires your approval.
By default, each tool invocation requires approval.

If you trust a tool and want to streamline your workflow, you can approve it
once for the entire session instead.

Session approvals apply to Chat only, not to flows.

## Manage tool approvals

Owners and administrators can control whether users can approve tools for a session. Settings cascade from instance to group to project.

Configure one of the following options for a group or instance:

- **On by default**: Users can approve tools once for a session. Groups and subgroups can turn this off.
- **Off by default**: (default) Users must approve each tool invocation. Groups and subgroups can turn this on.
- **Always off**: Users cannot approve tools for a session. Groups and subgroups cannot override this setting.

#### Manage default settings

Configure the default tool approval setting for your instance or top-level group.

{{< tabs >}}

{{< tab title="GitLab.com" >}}

Prerequisites:

- The Owner role for the top-level group.

To configure default tool approval settings:

1. In the top bar, select **Search or go to** and find your group.
1. Select **Settings** > **GitLab Duo**.
1. From the **Tool approval for session** dropdown list, select your preferred option.

{{< /tab >}}

{{< tab title="GitLab Self-Managed" >}}

Prerequisites:

- Administrator access.

To configure default tool approval settings:

1. In the upper-right corner, select **Admin**.
1. Select **GitLab Duo**.
1. From the **Tool approval for session** dropdown list, select your preferred option.

{{< /tab >}}

{{< tab title="GitLab Dedicated" >}}

Prerequisites:

- Administrator access.

To configure default tool approval settings:

1. In the upper-right corner, select **Admin**.
1. Select **GitLab Duo**.
1. From the **Tool approval for session** dropdown list, select your preferred option.

{{< /tab >}}

{{< /tabs >}}

#### Manage group or project settings

Configure tool approval settings for a specific group or project.

Prerequisites:

- The Owner role for the group, or the Maintainer role for the project.

To configure tool approval settings:

## Manage tool approvals (cont. 1)

1. In the top bar, select **Search or go to** and find your group or project.
1. Select **Settings** > **GitLab Duo**.
1. For groups, from the **Tool approval for session** dropdown list, select your preferred option.
1. For projects, select or clear the **Allow tool approval for session** checkbox.
