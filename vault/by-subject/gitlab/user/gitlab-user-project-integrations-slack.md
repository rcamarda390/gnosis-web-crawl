---
title: "Slack notifications (deprecated)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/slack
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Slack notifications (deprecated)."
relates_to: ["gitlab-user-project-integrations-slack-2"]
---

# Slack notifications (deprecated)

> Source: https://docs.gitlab.com/user/project/integrations/slack · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Slack notifications (deprecated).

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

> [!warning]
> This feature was [deprecated](https://gitlab.com/gitlab-org/gitlab/-/issues/435909) in GitLab 15.9.
> Use the [GitLab for Slack app](gitlab_slack_application.md) instead.

The Slack notifications integration enables your GitLab project to send events
(such as issue creation) to your existing Slack team as notifications. Setting up
Slack notifications requires configuration changes for both Slack and GitLab.

## Configure Slack

1. Sign in to your Slack team and [start a new Incoming WebHooks configuration](https://my.slack.com/services/new/incoming-webhook).
1. Identify the Slack channel where notifications should be sent to by default.
   Select **Add Incoming WebHooks integration** to add the configuration.
1. Copy the **Webhook URL** to use later when you configure GitLab.

## Configure GitLab

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/106760) in GitLab 15.9 to limit Slack channels to 10 per event.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/254341) in GitLab 19.5 to hide the integration for projects that have never used it.

{{< /history >}}

The **Slack notifications** integration is hidden from a project's **Settings** > **Integrations**
list when all of these are true:

- The GitLab for Slack app is enabled for the instance, so a replacement integration is available.
- The project has no Slack notifications integration of its own.
- The project does not inherit an instance-level Slack notifications integration.

A project that already has Slack notifications configured continues to see it in the list. So does
a project that inherits an instance-level integration. In both cases, GitLab keeps sending
notifications as before.

To configure Slack notifications:

## Configure GitLab (cont. 1)

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **Integrations**.
1. Select **Slack notifications**.
1. Under **Enable integration**, select the **Active** checkbox.
1. In the **Trigger** section, select the checkboxes for each type of GitLab
   event to send to Slack as a notification. For a full list, see
   [triggers for Slack notifications](#triggers-for-slack-notifications).
   By default, messages are sent to the channel you configured during
   [Slack configuration](#configure-slack).
1. Optional. To send messages to a different channel, multiple channels, or as
   a direct message:
   - *To send messages to channels,* enter the Slack channel names, separated by
     commas.
   - *To send direct messages,* use the Member ID found in the user's Slack profile.
1. In **Webhook**, enter the webhook URL you copied in the
   [Slack configuration](#configure-slack) step.
1. Optional. In **Username**, enter the username of the Slack bot that sends
   the notifications.
1. Select the **Notify only broken pipelines** checkbox to notify only on failures.
1. Select the **Notify only when status changes** checkbox to send notifications only when the pipeline status for the ref changes.
1. In the **Branches for which notifications are to be sent** dropdown list, select which types of branches
   to send notifications for.
1. Leave the **Labels to be notified** field blank to get all notifications, or
   add labels that the issue or merge request must have to trigger a
   notification.
1. Optional. Select **Test settings**.
1. Select **Save changes**.

Your Slack team now starts receiving GitLab event notifications as configured.
