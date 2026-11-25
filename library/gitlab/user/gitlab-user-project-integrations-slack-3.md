---
title: "Slack notifications (deprecated): Configure GitLab (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/slack
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Slack notifications (deprecated): Configure GitLab (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-slack.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-slack-2.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-slack-4.md
---

# Slack notifications (deprecated)

> Source: https://docs.gitlab.com/user/project/integrations/slack · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Slack notifications (deprecated): Configure GitLab (cont. 1).

## Configure GitLab (cont. 1)

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > Integrations.
1. Select Slack notifications.
1. Under Enable integration, select the Active checkbox.
1. In the Trigger section, select the checkboxes for each type of GitLab
   event to send to Slack as a notification. For a full list, see
   triggers for Slack notifications.
   By default, messages are sent to the channel you configured during
   Slack configuration.
1. Optional. To send messages to a different channel, multiple channels, or as
   a direct message:
   - *To send messages to channels,* enter the Slack channel names, separated by
     commas.
   - *To send direct messages,* use the Member ID found in the user's Slack profile.
1. In Webhook, enter the webhook URL you copied in the
   Slack configuration step.
1. Optional. In Username, enter the username of the Slack bot that sends
   the notifications.
1. Select the Notify only broken pipelines checkbox to notify only on failures.
1. Select the Notify only when status changes checkbox to send notifications only when the pipeline status for the ref changes.
1. In the Branches for which notifications are to be sent dropdown list, select which types of branches
   to send notifications for.
1. Leave the Labels to be notified field blank to get all notifications, or
   add labels that the issue or merge request must have to trigger a
   notification.
1. Optional. Select Test settings.
1. Select Save changes.

Your Slack team now starts receiving GitLab event notifications as configured.

## Triggers for Slack notifications

The following triggers are available for Slack notifications:

## Triggers for Slack notifications (cont. 1)

| Trigger name                                                              | Trigger event |
| ------------------------------------------------------------------------- | ------------- |
| Push                                                                  | A push to the repository. |
| Issue                                                                 | A work item is created, closed, or reopened. |
| Incident                                                              | An incident is created, closed, or reopened. |
| Confidential issue                                                    | A confidential work item is created, closed, or reopened. |
| Merge request                                                         | A merge request is created, merged, approved, closed, or reopened. |
| Note                                                                  | A comment is added. |
| Confidential note                                                     | An internal note or comment on a confidential work item is added. |
| Tag push                                                              | A new tag is pushed to the repository or removed. |
| Pipeline                                                              | A pipeline status changed. |
| Wiki page                                                             | A wiki page is created or updated. |
| Deployment                                                            | A deployment starts or finishes. |
| Alert                                                                 | A new, unique alert is recorded. |
| Group mention in public  | A group is mentioned in a public context. |
| Group mention in private | A group is mentioned in a confidential context. |
| [Vulnerability](https://docs.gitlab.com/user/application_security/vulnerabilities/_index.md) | A new, unique vulnerability is recorded. |
{.sortable}
