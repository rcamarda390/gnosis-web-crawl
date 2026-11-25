---
title: "GitLab for Slack app: Install from the GitLab for Slack page"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab for Slack app: Install from the GitLab for Slack page."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application-3.md
---

# GitLab for Slack app

> Source: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab for Slack app: Install from the GitLab for Slack page.

## Install from the GitLab for Slack page

To install the GitLab for Slack app from the GitLab for Slack page:

1. Go to the GitLab for Slack page at https://gitlab.example.com/-/profile/slack/edit.
1. From the dropdown list, select the top-level group or project to install the app in.
   To use GitLab Duo in Slack, select a top-level group.
1. Select. You're redirected to the Slack confirmation page.
1. On the Slack confirmation page:
   1. Optional. If you're signed in to more than one Slack workspace, in the upper right,
      from the dropdown list, select the workspace you want to install the app in.
      On GitLab Self-Managed and GitLab Dedicated, an administrator must first
      [enable support for multiple workspaces](https://docs.gitlab.com/administration/settings/slack_app.md#enable-support-for-multiple-workspaces) for the dropdown list to appear.
   1. Select.

A top-level group is available in the dropdown list when:

- You have the Owner role for the group.
- The group is not archived or scheduled for deletion.
- The group does not have the GitLab for Slack app yet, of its own or inherited.
  To change an existing installation, install the app from the group settings.
- On GitLab Self-Managed and GitLab Dedicated, beta and experimental features are turned on for the instance.

The dropdown list shows up to 100 groups.
If your group is not listed, install the app from the group settings instead.

## Install from the Slack Marketplace

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com

To install the GitLab for Slack app from the Slack Marketplace:

1. Go to the [GitLab for Slack page](https://gitlab.com/-/profile/slack/edit).
1. Select where to install the app, and approve it in Slack, as described in
   install from the GitLab for Slack page.

## Effect on the Slack notifications integration

The deprecated [Slack notifications](by-subject/gitlab/user/gitlab-user-project-integrations-slack.md) integration is hidden from the list of
integrations in a project's settings when all of the following are true:

- The GitLab for Slack app is available on the instance.
- The project has no Slack notifications integration, including one that is turned off
  or inherited from a group.
- No Slack notifications integration exists for the instance.

Hiding affects only the list. Projects that have Slack notifications configured still
see it in the list and keep receiving notifications.

## Reinstall the GitLab for Slack app

When GitLab releases new features for the GitLab for Slack app, you might have to reinstall the app to use these features.
The app uses
[granular permissions](https://medium.com/slack-developer-blog/more-precision-less-restrictions-a3550006f9c3).
Although functionality has not changed, you should reinstall the app.

To reinstall the GitLab for Slack app:

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. Select.
1. Select. You're redirected to the Slack confirmation page.
1. On the Slack confirmation page:
   1. Optional. If you're signed in to more than one Slack workspace, in the upper right,
      from the dropdown list, select the workspace you want to reinstall the app in.
      On GitLab Self-Managed and GitLab Dedicated, an administrator must first
      [enable support for multiple workspaces](https://docs.gitlab.com/administration/settings/slack_app.md#enable-support-for-multiple-workspaces) for the dropdown list to appear.
   1. Select.

The GitLab for Slack app is updated for all projects that use the integration.

Alternatively, you can [configure the integration](https://about.gitlab.com/solutions/slack/) again.
