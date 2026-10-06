---
title: "Slack notifications (deprecated): Triggers for Slack notifications"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/slack
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Slack notifications (deprecated): Triggers for Slack notifications."
relates_to: ["gitlab-user-project-integrations-slack", "gitlab-user-project-integrations-slack-3"]
---

# Slack notifications (deprecated)

> Source: https://docs.gitlab.com/user/project/integrations/slack · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Slack notifications (deprecated): Triggers for Slack notifications.

## Triggers for Slack notifications

The following triggers are available for Slack notifications:

| Trigger name                                                              | Trigger event |
| ------------------------------------------------------------------------- | ------------- |
| **Push**                                                                  | A push to the repository. |
| **Issue**                                                                 | A work item is created, closed, or reopened. |
| **Incident**                                                              | An incident is created, closed, or reopened. |
| **Confidential issue**                                                    | A confidential work item is created, closed, or reopened. |
| **Merge request**                                                         | A merge request is created, merged, approved, closed, or reopened. |
| **Note**                                                                  | A comment is added. |
| **Confidential note**                                                     | An internal note or comment on a confidential work item is added. |
| **Tag push**                                                              | A new tag is pushed to the repository or removed. |
| **Pipeline**                                                              | A pipeline status changed. |
| **Wiki page**                                                             | A wiki page is created or updated. |
| **Deployment**                                                            | A deployment starts or finishes. |
| **Alert**                                                                 | A new, unique alert is recorded. |
| **[Group mention](#trigger-notifications-for-group-mentions) in public**  | A group is mentioned in a public context. |
| **[Group mention](#trigger-notifications-for-group-mentions) in private** | A group is mentioned in a confidential context. |

## Triggers for Slack notifications (cont. 1)

| Trigger name                                                              | Trigger event |
| ------------------------------------------------------------------------- | ------------- |
| [**Vulnerability**](../../application_security/vulnerabilities/_index.md) | A new, unique vulnerability is recorded. |

## Trigger notifications for group mentions

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/417751) in GitLab 16.4.
- Restrictions on notification triggers [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/134677) in GitLab 18.3 [with a feature flag](../../../administration/feature_flags/_index.md) named `group_mention_access_check`. Disabled by default.

{{< /history >}}

To trigger a [notification event](#triggers-for-slack-notifications) for a group mention, use `@<group_name>` in:

- Issue and merge request descriptions
- Comments on issues, merge requests, and commits

Notifications are triggered only if all direct group members have permission to view the resource
(for example, merge request) where the mention is made. A notification will only be sent to at most 3 groups per event.

## Troubleshooting

If your Slack integration is not working, start troubleshooting by
searching through the [Sidekiq logs](../../../administration/logs/_index.md#sidekiqlog)
for errors relating to your Slack service.

## Error: `Something went wrong on our end`

You might get this generic error message in the GitLab UI.
Review [the logs](../../../administration/logs/_index.md#productionlog) to find
the error message and keep troubleshooting from there.
