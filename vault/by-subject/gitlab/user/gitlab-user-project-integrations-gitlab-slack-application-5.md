---
title: "GitLab for Slack app: Configure notifications"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab for Slack app: Configure notifications."
relates_to: ["gitlab-user-project-integrations-gitlab-slack-application", "gitlab-user-project-integrations-gitlab-slack-application-4", "gitlab-user-project-integrations-gitlab-slack-application-6"]
---

# GitLab for Slack app

> Source: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab for Slack app: Configure notifications.

## Configure notifications

To configure Slack notifications:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **Integrations**.
1. Select **GitLab for Slack app**.
1. In the **Trigger** section:
   - Select the checkbox for each GitLab [event](#notification-events) you want to receive notifications for in Slack.
   - For each checkbox you select, enter the names of the Slack channels you want to receive notifications.
     You can enter up to 10 channel names separated by commas (for example, `#channel-one, #channel-two`).

     > [!note]
     > If the Slack channel is private, you must [add the GitLab for Slack app to the channel](#receive-notifications-to-a-private-channel).

1. Optional. In the **Notification settings** section:
   - Select the **Notify only broken pipelines** checkbox
     to receive notifications for failed pipelines only.
   - Select the **Notify only when status changes** checkbox
     to receive notifications only when the pipeline status for the ref changes.
   - From the **Branches for which notifications are to be sent** dropdown list,
     select the branches you want to receive notifications for.

     Notifications are also sent for pipelines triggered by tags created from these branches.

     Notifications for vulnerabilities are only triggered by the default branch,
     regardless of the selected branches.
     For more details, see [issue 469373](https://gitlab.com/gitlab-org/gitlab/-/issues/469373).
   - For **Labels to be notified**, enter any or all of the labels a GitLab
     issue, merge request, or comment must have to receive notifications for.
     Leave blank to receive notifications for all events.
1. Optional. Select **Test settings**.
1. Select **Save changes**.

## Receive notifications to a private channel

To receive notifications to a private Slack channel, you must add the GitLab for Slack app to the channel:

1. Mention the app in the channel by entering `@GitLab`.
1. Select **Add to Channel**.

## Notification events

The following GitLab events can trigger notifications in Slack:

## Notification events (cont. 1)

| Event                                                                 | Description |
| --------------------------------------------------------------------- | ----------- |
| Push                                                                  | A push is made to the repository. |
| Issue                                                                 | A work item is created, closed, or reopened. |
| Confidential issue                                                    | A confidential work item is created, closed, or reopened. |
| Merge request                                                         | A merge request is created, merged, approved, closed, or reopened. |
| Note                                                                  | A comment is added. |
| Confidential note                                                     | An internal note or comment on a confidential work item is added. |
| Tag push                                                              | A tag is pushed to the repository or removed. |
| Pipeline                                                              | A pipeline status changes. |
| Wiki page                                                             | A wiki page is created or updated. |
| Deployment                                                            | A deployment is started or finished. |
| [Group mention](#trigger-notifications-for-group-mentions) in public  | A group is mentioned in a public channel. |
| [Group mention](#trigger-notifications-for-group-mentions) in private | A group is mentioned in a private channel. |
| [Incident](../../../operations/incident_management/slack.md)          | An incident is created, closed, or reopened. |
| [Vulnerability](../../application_security/vulnerabilities/_index.md) | A new, unique vulnerability is recorded on the default branch. |
| Alert                                                                 | A new, unique alert is recorded. |
