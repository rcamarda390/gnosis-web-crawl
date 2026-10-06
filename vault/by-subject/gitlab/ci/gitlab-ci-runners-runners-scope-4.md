---
title: "Manage runners: Create a group runner with a runner authentication token"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/runners_scope
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Manage runners: Create a group runner with a runner authentication token."
relates_to: ["gitlab-ci-runners-runners-scope", "gitlab-ci-runners-runners-scope-3", "gitlab-ci-runners-runners-scope-5"]
---

# Manage runners

> Source: https://docs.gitlab.com/ci/runners/runners_scope · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Manage runners: Create a group runner with a runner authentication token.

## Create a group runner with a runner authentication token

Prerequisites:

- You must have the Owner role for the group.

You can create a group runner for GitLab Self-Managed or for GitLab.com.
When you create a runner, it is assigned a runner authentication token that you use to register it.
The runner uses the token to authenticate with GitLab when it picks up jobs from the job queue.

To create a group runner:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Build** > **Runners**.
1. Select **Create group runner**.
1. In the **Tags** section, in the **Tags** field, enter the job tags to specify jobs the runner can run.
   If there are no job tags for this runner, select **Run untagged**.
1. Optional. In the **Runner description** field, add a runner description
   that displays in GitLab.
1. Optional. In the **Configuration** section, add additional configurations.
1. Select **Create runner**.
1. Select the platform where GitLab Runner is installed.
1. Complete the onscreen instructions:
   - For Linux, macOS, and Windows, when prompted by the command line:
     - For the `GitLab instance URL`, use the URL for your GitLab instance. For example, if your project
       is hosted on `gitlab.example.com/yourname/yourproject`, your GitLab instance URL is `https://gitlab.example.com`.
     - For the `executor`, enter the type of [executor](https://docs.gitlab.com/runner/executors/).
       The executor is the environment where the runner executes the job.
   - For Google Cloud, see [Provisioning runners in Google Cloud](provision_runners_google_cloud.md).

You can also [use the API](../../api/users.md#create-a-runner-linked-to-a-user) to create a runner.

> [!note]
> The runner authentication token displays in the UI for only a short period of time during registration.

## Create a group runner with a registration token (deprecated)

{{< history >}}

- Path changed from **Settings** > **CI/CD** > **Runners**.

{{< /history >}}

> [!warning]
> The option to pass runner registration tokens and support for certain configuration arguments is considered legacy
> and is not recommended.
> Use the [runner creation workflow](https://docs.gitlab.com/runner/register/#register-with-a-runner-authentication-token)
> to generate an authentication token to register runners. This process provides full
> traceability of runner ownership and enhances your runner fleet's security.
> For more information, see
> [Migrating to the new runner registration workflow](new_creation_workflow.md).

Prerequisites:

- Runner registration tokens must be [enabled](#enable-use-of-runner-registration-tokens-in-projects-and-groups) in the top-level group.
- You must have the Owner role for the group.

To create a group runner:

1. [Install GitLab Runner](https://docs.gitlab.com/runner/install/).
1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Build** > **Runners**.
1. In the upper-right corner, select **Register a group runner**.
1. Select **Show runner installation and registration instructions**.
   These instructions include the token, URL, and a command to register a runner.

Alternately, you can copy the registration token and follow the documentation for
how to [register a runner](https://docs.gitlab.com/runner/register/#register-with-a-runner-registration-token-legacy).
