---
title: "Labels: Receive notifications when a label is used"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/labels
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Labels: Receive notifications when a label is used."
relates_to: ["gitlab-user-project-labels", "gitlab-user-project-labels-5", "gitlab-user-project-labels-7"]
---

# Labels

> Source: https://docs.gitlab.com/user/project/labels · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Labels: Receive notifications when a label is used.

## Receive notifications when a label is used

You can subscribe to a label to [receive notifications](../profile/notifications.md) whenever the
label is assigned to an issue, merge request, or epic.

To subscribe to a label:

1. [View the label list page.](#view-available-labels)
1. To the right of any label, select **Subscribe**.
1. Optional. If you are subscribing to a group label from a project, select either:
   - **Subscribe at project level** to be notified about events in this project.
   - **Subscribe at group level** to be notified about events in the whole group.

## Set label priority

{{< history >}}

- Minimum role to set label priority [changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) from Reporter to Planner in GitLab 17.7.

{{< /history >}}

Labels can have relative priorities, which are used when you sort issue and merge request lists
by [label priority](issues/sorting_issue_lists.md#sorting-by-label-priority) and [priority](issues/sorting_issue_lists.md#sorting-by-priority).

When prioritizing labels, you must do it from a project.
It's not possible to do it from the group label list.

> [!note]
> Priority sorting is based on the highest priority label only.
> [Issue 14523](https://gitlab.com/gitlab-org/gitlab/-/issues/14523) considers changing this.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

To prioritize a label:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Manage** > **Labels**.
1. Next to a label you want to prioritize, select the star ({{< icon name="star-o" >}}).

![A list of labels set as prioritized.](img/labels_prioritized_v13_5.png)

This label now appears at the top of the label list, under **Prioritized Labels**.

To change the relative priority of these labels, drag them up and down the list.
The labels higher in the list get higher priority.

To learn what happens when you sort by priority or label priority, see
[sorting and ordering issue lists](issues/sorting_issue_lists.md).

## Lock labels when a merge request is merged

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab Self-Managed
- Status: Beta

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/408676) in GitLab 16.3 [with a feature flag](../../administration/feature_flags/_index.md) named `enforce_locked_labels_on_merge`. This feature is [beta](../../policy/development_stages_support.md). Disabled by default.
- Minimum role to lock labels [changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) from Reporter to Planner in GitLab 17.7.

{{< /history >}}

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.
> This feature is available for testing, but not ready for production use.

To comply with certain auditing requirements, you can set a label to be locked.
When a merge request with locked labels gets merged, nobody can remove them from the MR.

When you add locked labels to issues or epics, they behave like regular labels.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project or group.

> [!warning]
> After you set a label as locked, nobody can undo it or delete the label.

To set a label to get locked on merge:

1. In the top bar, select **Search or go to** and find your group or project.
1. Select **Manage** > **Labels**.
1. Next to the label you want to edit, select the vertical ellipsis ({{< icon name="ellipsis_v" >}}), and then select **Edit**.
1. Select the **Lock label after a merge request is merged** checkbox.
1. Select **Save changes**.
