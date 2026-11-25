---
title: "GitLab for Slack app"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab for Slack app."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application-2.md
---

# GitLab for Slack app

> Source: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab for Slack app.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

> [!note]
> For administrator documentation, see [GitLab for Slack app administration](https://docs.gitlab.com/administration/settings/slack_app.md).

The GitLab for Slack app is a native Slack app that provides slash commands, notifications,
and the GitLab Duo integration in your Slack workspace. GitLab links your Slack user
with your GitLab user so that any command you run in Slack is run by your linked GitLab user.

On GitLab.com, you can install the app from the
[Slack Marketplace](https://slack.com/marketplace/A676ADMV5-gitlab).

## Install the GitLab for Slack app

You can install the GitLab for Slack app on a top-level group, a subgroup, or a project:

- To use slash commands and notifications, install the app on any group or project.
- To also use GitLab Duo in Slack, install the app on a top-level group.
  A subgroup or project install does not turn on GitLab Duo in Slack.

You can start from the settings of the group or project, or from the GitLab for Slack page.

Prerequisites:

- You must have the [appropriate permissions to add apps to your Slack workspace](https://slack.com/help/articles/202035138-Add-apps-to-your-Slack-workspace).
- On GitLab Self-Managed, an administrator must [turn on the integration](https://docs.gitlab.com/administration/settings/slack_app.md).

## Install from the group or project settings

- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/175803) in GitLab 17.8. Feature flag gitlab_for_slack_app_instance_and_group_level removed.

Prerequisites:

- To use GitLab Duo in Slack, you must have the Owner role for the top-level group.

To install the GitLab for Slack app from the project or group settings:

1. In the top bar, select and find your project or group.
   To use GitLab Duo in Slack, find a top-level group.
1. In the left sidebar, select >.
1. Select.
1. Select. You're redirected to the Slack confirmation page.
1. On the Slack confirmation page:
   1. Optional. If you're signed in to more than one Slack workspace, in the upper right,
      from the dropdown list, select the workspace you want to install the app in.
      On GitLab Self-Managed and GitLab Dedicated, an administrator must first
      [enable support for multiple workspaces](https://docs.gitlab.com/administration/settings/slack_app.md#enable-support-for-multiple-workspaces) for the dropdown list to appear.
   1. Select.

When you install the app for a group, the integration is also turned on for all subgroups and
projects in the group that don't already have the integration configured.
Subgroups and projects that already have the integration configured are not affected,
but can use the inherited settings at any time.
For more information, see [manage group default settings for a project integration](by-subject/gitlab/user/gitlab-user-project-integrations.md).
Each project gets a project-specific alias based on its project path, which you can use in
slash commands.

The first top-level group that installs the app
for a Slack workspace becomes the GitLab Duo group of that workspace.
All GitLab Duo sessions from the Slack workspace run in this group
and use its GitLab Duo settings and credits.
For more information, see choose where GitLab Duo runs.
