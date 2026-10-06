---
title: "Use the GitLab Duo CLI: Auto mode (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/use
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Use the GitLab Duo CLI: Auto mode (cont. 1)."
relates_to: ["gitlab-user-gitlab-duo-cli-use", "gitlab-user-gitlab-duo-cli-use-3", "gitlab-user-gitlab-duo-cli-use-5"]
---

# Use the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/use · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Use the GitLab Duo CLI: Auto mode (cont. 1).

## Auto mode (cont. 1)

The **Auto mode** setting is off by default.
Auto mode must be turned on for your group or project before you can use it.
Subgroups and projects inherit the setting from their parent group.

{{< tabs >}}

{{< tab title="Group" >}}

Prerequisites:

- The Owner role for the group.

To turn on auto mode for a group:

1. In the top bar, select **Search or go to** and find your group.
1. Select **Settings** > **GitLab Duo**.
1. Select **Change configuration**.
1. From the **Auto mode** dropdown list, select one of the following options:
   - **On by default**: Auto mode is available. Subgroups and projects can turn it off.
   - **Off by default**: Auto mode is not available. Subgroups and projects can turn it on.
   - **Always off**: Auto mode is not available. Subgroups and projects cannot turn it on.
1. Select **Save changes**.

{{< /tab >}}

{{< tab title="Project" >}}

If a parent group has set auto mode to **Always off**, the project setting is locked and cannot be turned on.

Prerequisites:

- The Maintainer or Owner role for the project.

To turn on auto mode for a project:

1. In the top bar, select **Search or go to** and find your project.
1. Select **Settings** > **General**.
1. Expand **GitLab Duo**.
1. Turn on the **Auto mode** toggle.
1. Select **Save changes**.

{{< /tab >}}

{{< /tabs >}}

#### Use auto mode

Prerequisites:

- GitLab Duo CLI 9.22.0 or later.
- Auto mode turned on for your project.

To use auto mode:

1. Start or restart the GitLab Duo CLI in your project to pick up the setting.
1. Press <kbd>Tab</kbd> until the mode under the `>` prompt shows `auto`.
1. Enter your prompt. Auto mode applies from that prompt onward.

To stop using auto mode, press <kbd>Tab</kbd> to switch to another mode.
The change applies to your next prompt.

Auto mode does not persist between sessions.
Each new or resumed session, including a session you start with `/new`, starts in build mode.

#### Troubleshooting auto mode

## Auto mode (cont. 2)

If `auto` does not appear when you press <kbd>Tab</kbd>:

1. Confirm that the **Auto mode** setting is turned on for your project.
1. Confirm that no parent group is set to **Always off**.
1. Restart the GitLab Duo CLI.

## Headless mode

> [!caution]
> Use headless mode with caution and in a controlled [sandbox environment](../../editor_extensions/security_considerations.md#use-development-containers-for-isolation).

To run a workflow in non-interactive mode, use the command for your setup:

{{< tabs >}}

{{< tab title="glab" >}}

Use `glab duo cli run`:

```shell
glab duo cli run --goal "Your goal or prompt here"
```

For example, you can run an ESLint command and pipe errors to the GitLab Duo CLI to resolve:

```shell
glab duo cli run --goal "Fix these errors: $eslint_output"
```

{{< /tab >}}

{{< tab title="duo" >}}

Use `duo run`:

```shell
duo run --goal "Your goal or prompt here"
```

For example, you can run an ESLint command and pipe errors to the GitLab Duo CLI to resolve:

```shell
duo run --goal "Fix these errors: $eslint_output"
```

{{< /tab >}}

{{< /tabs >}}

When you use headless mode, the GitLab Duo CLI:

- Bypasses manual tool approvals and automatically approves all tools for use.
- Does not maintain context from previous conversations.
  A new workflow starts every time you execute the `run` command.

## Select a model

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.68.0) model selection option and environment variable in GitLab Duo CLI 8.68.0, during the GitLab 18.10 release.
- [Introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v8.76.0) model selection slash command in GitLab Duo CLI 8.76.0, during the GitLab 18.10 release.

{{< /history >}}

You can select a model for interactive mode or headless mode.
