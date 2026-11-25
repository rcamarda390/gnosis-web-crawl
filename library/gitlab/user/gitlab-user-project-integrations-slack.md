---
title: "Slack notifications (deprecated)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/slack
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Slack notifications (deprecated)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-slack-2.md
---

# Slack notifications (deprecated)

> Source: https://docs.gitlab.com/user/project/integrations/slack · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Slack notifications (deprecated).

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

> [!warning]
> This feature was [deprecated](https://gitlab.com/gitlab-org/gitlab/-/issues/435909) in GitLab 15.9.
> Use the [GitLab for Slack app](by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application.md) instead.

The Slack notifications integration enables your GitLab project to send events
(such as issue creation) to your existing Slack team as notifications. Setting up
Slack notifications requires configuration changes for both Slack and GitLab.

## Comparison with the GitLab for Slack app

Both integrations send the same events with the same notification settings. For
each event, you enter up to 10 Slack channel names, separated by commas. In both
integrations, you can limit notifications to:

- Broken pipelines only
- Pipeline status changes only
- Selected branches
- Events with selected labels

You can configure both integrations for the project, group, or instance.

You install the GitLab for Slack app from the integration settings of your project,
group, or instance.
On GitLab Self-Managed and GitLab Dedicated, the app appears there only after an
administrator configures it for the instance.
For more information, see
[GitLab for Slack app administration](https://docs.gitlab.com/administration/settings/slack_app.md).

They differ in the following ways:

| Feature | Slack notifications | GitLab for Slack app |
| ------- | ------------------- | -------------------- |
| Status | Deprecated in GitLab 15.9. | Current and recommended. |
| Setup | Paste a Slack incoming webhook URL into GitLab. | Install a native Slack app from GitLab. |
| Capabilities | Notifications only. | Notifications, slash commands, and the [GitLab Duo integration](by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application.md). |
| Credentials | A webhook URL stored in GitLab. Anyone with the URL can post to the channel. | An OAuth bot token stored in GitLab. |
| Availability | No administrator setup required. | On GitLab Self-Managed and GitLab Dedicated, an administrator must configure the app before it appears. |

## Migrate to the GitLab for Slack app

Migrate to the GitLab for Slack app to keep receiving Slack notifications and to
use slash commands and the GitLab Duo integration.

Settings do not transfer automatically, so you must repeat your configuration in
the new integration. You can run both integrations at the same time during the
migration. Until you turn off Slack notifications, each event is delivered twice.

Prerequisites:

- The GitLab for Slack app must be available on your instance.
  On GitLab Self-Managed and GitLab Dedicated, an administrator must configure
  the app first.
- You must have at least the Maintainer role for the project, the Owner role for
  the group, or administrator access for the instance where Slack notifications
  is configured.
- You must have
  [permission to add apps to your Slack workspace](https://slack.com/help/articles/202035138-Add-apps-to-your-Slack-workspace).

These steps describe migrating a project-level integration. If Slack
notifications is configured at the group or instance level, follow the same steps
at that level instead:

- For a group, in the top bar, select Search or go to and find your group.
- For the instance, in the upper-right corner, select Admin.

Then, in the left sidebar, select Settings > Integrations.

To migrate to the GitLab for Slack app:
