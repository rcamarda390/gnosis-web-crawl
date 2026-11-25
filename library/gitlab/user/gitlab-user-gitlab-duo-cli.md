---
title: "GitLab Duo CLI (duo)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo CLI (duo)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-2.md
---

# GitLab Duo CLI (duo)

> Source: https://docs.gitlab.com/user/gitlab_duo_cli · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo CLI (duo).

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Model information:

- [Default LLM](by-subject/gitlab/user/gitlab-user-duo-agent-platform-model-selection.md)
- Available on [GitLab Duo with self-hosted models](https://docs.gitlab.com/administration/gitlab_duo_self_hosted/_index.md)

- Introduced as [experiment](https://docs.gitlab.com/policy/development_stages_support.md#experiment) in GitLab 18.9.
- [Added](https://gitlab.com/gitlab-org/cli/-/merge_requests/2838) to the GitLab CLI as an experiment in glab 1.87.0, during the GitLab 18.9 release.
- [Changed](https://gitlab.com/groups/gitlab-org/-/work_items/19716) from experiment to beta in GitLab 18.11.
- [Generally available](https://gitlab.com/groups/gitlab-org/-/work_items/19717) as GitLab Duo CLI 9.0.0 in GitLab 19.2.

The GitLab Duo CLI is a command-line interface tool that brings the GitLab Duo Agent Platform
to your terminal. Available for use with any operating system and editor, use the CLI to ask complex
questions about your codebase and to autonomously perform actions on your behalf.

In GitLab 19.4 and later, the GitLab Duo CLI uses the [Developer Flow](https://docs.gitlab.com/project/merge_requests/developer.md#use-the-flow-in-the-gitlab-duo-cli),
the same flow that creates merge requests from issues in the GitLab UI.
The flow runs where you run the CLI, in both interactive and headless mode.

The GitLab Duo CLI can help you:

- Understand your codebase structure, cross-file functionality, and individual code snippets.
- Build, modify, refactor, and modernize code.
- Troubleshoot errors and fix code issues.
- Automate CI/CD configuration, troubleshoot pipeline errors, and optimize pipelines.
- Perform multi-step development tasks autonomously.

> [!note]
> The GitLab Duo CLI is now generally available. Update to
> GitLab Duo CLI 9.0.0 or later for the full generally available experience.

## GitLab Duo CLI (duo) (continued 1)

You can use the GitLab Duo CLI through the [GitLab CLI](https://docs.gitlab.com/cli/) (glab),
or install and use the GitLab Duo CLI (duo) as a standalone AI tool.

The GitLab Duo CLI offers two modes:

- Interactive mode: Provides a chat experience similar to GitLab Duo Chat in the GitLab UI or in
  editor extensions. Supports build and plan modes.
- Headless mode: Enables non-interactive use in runners, scripts, and other automated workflows.

It also supports [custom instructions](by-subject/gitlab/user/gitlab-user-duo-agent-platform-customize.md) set for
the GitLab Duo Agent Platform, including chat-rules.md, AGENTS.md, and SKILL.md files.

## Get started

1. [Install and set up](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-set-up.md) the GitLab Duo CLI.
1. [Use](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use.md) the GitLab Duo CLI, either in interactive or headless mode.
1. [Customize](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize.md) the GitLab Duo CLI to better fit your workflow or use case.
1. Change [settings](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-settings.md) for yourself, or enforce them for your organization.
1. Review the [reference documentation](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-reference.md) to learn more about how you can use the GitLab Duo CLI.

## Manage GitLab Duo CLI access

- Offering: GitLab Self-Managed, GitLab Dedicated

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/242250) in GitLab 19.2.

By default, GitLab Duo CLI access is turned on.

On GitLab Self-Managed and GitLab Dedicated, you can turn GitLab Duo CLI access on or off for an instance.

Prerequisites:

- You must be an administrator.

1. In the upper-right corner, select Admin.
1. In the left sidebar, select GitLab Duo.
1. Select Change configuration.
1. Under GitLab Duo CLI, select or clear the Turn on GitLab Duo CLI access checkbox.
1. Select Save changes.

To enforce GitLab Duo CLI settings on users' machines, see [managed settings file](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-settings.md).
