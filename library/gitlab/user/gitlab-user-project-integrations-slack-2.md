---
title: "Slack notifications (deprecated): Migrate to the GitLab for Slack app (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/slack
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Slack notifications (deprecated): Migrate to the GitLab for Slack app (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-slack.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-slack-3.md
---

# Slack notifications (deprecated)

> Source: https://docs.gitlab.com/user/project/integrations/slack · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Slack notifications (deprecated): Migrate to the GitLab for Slack app (cont. 1).

## Migrate to the GitLab for Slack app (cont. 1)

1. Note your current configuration. In the top bar, select Search or go to
   and find your project. In the left sidebar, select Settings >
   Integrations, then select Slack notifications. Record the events
   you have selected, the channel names for each event, and your notification
   settings.
1. [Install the GitLab for Slack app](by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application.md).
1. In the GitLab for Slack app, re-enter the event selections, channel names,
   and notification settings you recorded. For more information, see
   [configure notifications](by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application.md).
1. If a target channel is private,
   [add the app to the channel](by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application.md).
1. Select Test settings and confirm the notification arrives in Slack.
1. Turn off the Slack notifications integration. Return to the
   Slack notifications settings from the first step. Under
   Enable integration, clear the Active checkbox, then select
   Save changes. Your configuration is retained, so you can turn it back on
   if you need to.
1. Confirm that notifications continue to arrive from the GitLab for Slack app.
1. In Slack, remove the incoming webhook integration you created in
   Configure Slack so it stops being a live credential.
   This step cannot be undone. After you remove the webhook, you can no longer
   roll back by turning Slack notifications back on, because the stored webhook
   URL stops working.

After you turn off Slack notifications, the integration remains in the
project's list of integrations.

## Configure Slack

1. Sign in to your Slack team and [start a new Incoming WebHooks configuration](https://my.slack.com/services/new/incoming-webhook).
1. Identify the Slack channel where notifications should be sent to by default.
   Select Add Incoming WebHooks integration to add the configuration.
1. Copy the Webhook URL to use later when you configure GitLab.

## Configure GitLab

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/106760) in GitLab 15.9 to limit Slack channels to 10 per event.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/254341) in GitLab 19.5 to hide the integration for projects that have never used it.

If Slack notifications is not in your project's list of integrations, see
[effect on the Slack notifications integration](by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application.md).

To configure Slack notifications:
