---
title: "Troubleshooting the GitLab Duo Agent Platform"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/troubleshooting
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Troubleshooting the GitLab Duo Agent Platform."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-troubleshooting-2.md
---

# Troubleshooting the GitLab Duo Agent Platform

> Source: https://docs.gitlab.com/user/duo_agent_platform/troubleshooting · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting the GitLab Duo Agent Platform.

If you are working with the GitLab Duo Agent Platform,
you might encounter the following issues.

## View logs

After a flow is created, you can view the flow's session by going to AI > Sessions.

The Details tab shows a link to the CI/CD job logs.
These logs can contain troubleshooting information.

## Flows not visible in the UI

If you are trying to run a flow but it's not visible in the GitLab UI:

1. Ensure you have at least the Developer role in the project.
1. Ensure GitLab Duo is [turned on and flows are allowed to execute](by-subject/gitlab/user/gitlab-user-gitlab-duo-turn-on-off.md).
1. Ensure the group you are in has been given permission [to use flows](https://docs.gitlab.com/administration/gitlab_duo/configure/access_control.md).

1. If it still does not work:
   1. Disable the affected flow in the top-level group and save the configuration.
   1. Enable the affected flow in the top-level group and save the configuration.
   1. Wait a few minutes for the setting to propagate across your groups.

## Insufficient permissions to create a new pipeline for imported projects

If you are trying to run foundational flows in an imported project or a project created from a template,
you might get the error: Error in creating workload: Insufficient permissions to create a new pipeline.

To fix this issue:

1. Go to the top-level group.
1. Select Settings > General.
1. Expand GitLab Duo features.
1. Under Flow execution, identify the foundational flows you want to turn on.
1. Disable the flows in the top-level group and save the configuration.
1. Enable the same flows in the top-level group and save the configuration.
1. Wait a few minutes for the setting to propagate across projects in the group.

## Error: Your request was valid but Workflow failed to complete it

Flows require the project repository to have at least one commit.
If you run a flow in a project with no commits, you get the error:
Your request was valid but Workflow failed to complete it. Please try again.

This error occurs because the flow cannot find the default branch
in a repository with no commits.

To fix this issue, push an initial commit to the project before you run a flow.
For example, add a README.md file.

## Error: Workflow could not use your token to connect to your GitLab instance

When you use the GitLab Duo Agent Platform in the GitLab Duo CLI or your IDE, you might get the error:
Workflow could not use your token to connect to your GitLab instance.

This issue can occur when:

- You are using a GitLab Duo Agent Platform trial.
- You selected a frontier model that is not included in trials.
- You are using an earlier version of the GitLab Duo CLI or your editor extension.

To resolve this issue, either:

- Select another available model. For more information, see
  [model selection](by-subject/gitlab/user/gitlab-user-duo-agent-platform-model-selection.md).
- [Buy GitLab Credits](https://docs.gitlab.com/subscriptions/gitlab_credits.md#buy-gitlab-credits).

To get a more detailed error message, update the GitLab Duo CLI or your editor extension to the latest version.

For more information, see [GitLab Duo Agent Platform trials](https://docs.gitlab.com/subscriptions/free_trials.md#gitlab-duo-agent-platform-trials).
