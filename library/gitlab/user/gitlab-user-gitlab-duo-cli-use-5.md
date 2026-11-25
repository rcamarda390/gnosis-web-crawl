---
title: "Use the GitLab Duo CLI: Auto mode (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/use
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Use the GitLab Duo CLI: Auto mode (cont. 2)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use-4.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use-6.md
---

# Use the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/use · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the GitLab Duo CLI: Auto mode (cont. 2).

## Auto mode (cont. 2)

1. Start or restart the GitLab Duo CLI in your project to pick up the setting.
1. Press <kbd>Tab</kbd> until the mode under the > prompt shows auto.
1. Enter your prompt. Auto mode applies from that prompt onward.

To stop using auto mode, press <kbd>Tab</kbd> to switch to another mode.
The change applies to your next prompt.

Auto mode does not persist between sessions.
Each new or resumed session starts in build mode unless you set a different [default mode](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-settings.md).

#### Troubleshooting auto mode

If auto does not appear when you press <kbd>Tab</kbd>:

1. Confirm that the Auto mode setting is turned on for your project.
1. Confirm that no parent group is set to Always off.
1. Restart the GitLab Duo CLI.

## Headless mode

> [!caution]
> Use headless mode with caution and in a controlled [sandbox environment](https://docs.gitlab.com/editor_extensions/security_considerations.md#use-development-containers-for-isolation).

To run a workflow in non-interactive mode, use the command for your setup:

glab:

Use glab duo cli run:

```shell
glab duo cli run --goal "Your goal or prompt here"
```

For example, you can run an ESLint command and pipe errors to the GitLab Duo CLI to resolve:

```shell
glab duo cli run --goal "Fix these errors: $eslint_output"
```

duo:

Use duo run:

```shell
duo run --goal "Your goal or prompt here"
```

For example, you can run an ESLint command and pipe errors to the GitLab Duo CLI to resolve:

```shell
duo run --goal "Fix these errors: $eslint_output"
```

When you use headless mode, the GitLab Duo CLI:

- In GitLab 19.4 and later, runs the [Developer Flow](https://docs.gitlab.com/user/project/merge_requests/developer.md#use-the-flow-in-the-gitlab-duo-cli).
- Bypasses manual tool approvals and automatically approves all tools for use.
- Does not maintain context from previous conversations.
  A new workflow starts every time you execute the run command.

## Provide images as context

- [Introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v9.27.0) in GitLab Duo CLI 9.27.0, during the GitLab 19.5 release, [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named dap_tool_image_input. Disabled by default.
- [Enabled on GitLab.com, GitLab Self-Managed, and GitLab Dedicated](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/work_items/2806) in GitLab 19.6.
- Support for self-hosted models [added](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/work_items/3335) in GitLab 19.6.
- Support for attachments outside the current project [added](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/work_items/3281) in GitLab 19.6.
  - [Added](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v10.2.0) in GitLab Duo CLI 10.2.0.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

Prerequisites:

- GitLab Duo CLI 9.27.0 or later.
- A model that accepts image input. For a self-hosted model, an administrator can
  [declare whether the model reads images](https://docs.gitlab.com/administration/gitlab_duo_self_hosted/configure_duo_features.md#declare-image-support-for-a-self-hosted-model).

When you run GitLab Duo CLI locally in interactive or headless mode,
GitLab Duo can read images and use them as context.
The CLI can read:

- Image files in the repository.
- Images attached to an issue, merge request, epic, or comment.

You cannot upload an image directly in your prompt.
Instead, name an image that already exists:

## Provide images as context (cont. 1)

- For a file in the repository, give the file path. For example, docs/architecture.png.
- For an attachment, give the upload reference as it appears in the Markdown.
  For example, /uploads/<secret>/screenshot.png.
- For an attachment outside the current project, such as on an epic, give its full URL.
  For example, https://gitlab.example.com/-/group/<id>/uploads/<secret>/screenshot.png.
  This requires GitLab Duo CLI 10.2.0 or later.
