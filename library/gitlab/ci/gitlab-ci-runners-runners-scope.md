---
title: "Manage runners"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/runners_scope
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Manage runners."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope-2.md
---

# Manage runners

> Source: https://docs.gitlab.com/ci/runners/runners_scope · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage runners.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

GitLab Runner has the following types of runners, which are available based on who you want to have access:

- Instance runners are available to all groups and projects in a GitLab instance.
- Group runners are available to all projects and subgroups in a group.
- Project runners are associated with specific projects.
  Typically, project runners are used by one project at a time.

## Instance runners

Instance runners are available to every project in a GitLab instance.

Use instance runners when you have multiple jobs with similar requirements. Rather than
having multiple runners idling for many projects, you can have a few runners that handle
multiple projects.

If you are using GitLab Self-Managed, administrators can:

- [Install GitLab Runner](https://docs.gitlab.com/runner/install/) and register an instance runner.
- Configure a maximum number of instance runner [compute minutes for each group](https://docs.gitlab.com/administration/cicd/compute_minutes.md#set-the-compute-quota-for-a-group).

If you are using GitLab.com:

- You can select from a list of [instance runners that GitLab maintains](by-subject/gitlab/ci/gitlab-ci-runners.md).
- The instance runners consume the [compute minutes](https://docs.gitlab.com/ci/pipelines/compute_minutes.md)
  included with your account.

## Create an instance runner with a runner authentication token

Prerequisites:

- You must be an administrator.

When you create a runner, it is assigned a runner authentication token that you use to register it. The runner uses the token to authenticate with GitLab when picking up jobs from the job queue.

To create an instance runner:

1. In the upper-right corner, select.
1. In the left sidebar, select >.
1. Select.
1. Select the operating system where GitLab Runner is installed.
1. In the section, in the field, enter the job tags to specify jobs the runner can run.
   If there are no job tags for this runner, select.
1. Optional. In the field, to add a runner description
   that displays in GitLab, enter a runner description.
1. Optional. In the section, add additional configurations.
1. Select.
1. Follow the on-screen instructions to register the runner from the command line. When prompted by the command line:
   - For the GitLab instance URL, use the URL for your GitLab instance. For example, if your project
     is hosted on gitlab.example.com/yourname/yourproject, your GitLab instance URL is https://gitlab.example.com.
   - For the executor, enter the type of [executor](https://docs.gitlab.com/runner/executors/). The executor is the
     environment where the runner executes the job.

You can also [use the API](https://docs.gitlab.com/api/users.md#create-a-runner-linked-to-a-user) to create a runner.

> [!note]
> The runner authentication token displays in the UI for a limited period of time during registration. After you register the runner,
> the authentication token is stored in the config.toml.

## Create an instance runner with a registration token (deprecated)

> [!warning]
> The option to pass runner registration tokens and support for certain configuration arguments is considered legacy
> and is not recommended.
> Use the [runner creation workflow](https://docs.gitlab.com/runner/register/#register-with-a-runner-authentication-token)
> to generate an authentication token to register runners. This process provides full
> traceability of runner ownership and enhances your runner fleet's security.
> For more information, see
> [Migrating to the new runner registration workflow](https://docs.gitlab.com/ci/runners/new_creation_workflow.md).

Prerequisites:

- Runner registration tokens must be [enabled](https://docs.gitlab.com/administration/settings/continuous_integration.md#control-runner-registration) in the area.
- You must be an administrator.

To create an instance runner:

1. In the upper-right corner, select.
1. In the left sidebar, select >.
1. Select.
1. Copy the registration token.
1. [Register the runner](https://docs.gitlab.com/runner/register/#register-with-a-runner-registration-token-legacy).
