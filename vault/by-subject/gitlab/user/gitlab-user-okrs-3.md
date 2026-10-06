---
title: "Objectives and key results (OKR): Assign labels"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/okrs
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Objectives and key results (OKR): Assign labels."
relates_to: ["gitlab-user-okrs", "gitlab-user-okrs-2", "gitlab-user-okrs-4"]
---

# Objectives and key results (OKR)

> Source: https://docs.gitlab.com/user/okrs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Objectives and key results (OKR): Assign labels.

## Assign labels

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

{{< /history >}}

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

Use [labels](project/labels.md) to organize OKRs among teams.

To add labels to an OKR:

1. [Open the objective](#view-an-objective) or [key result](#view-a-key-result) that you want to edit.
1. Next to **Labels**, select **Add labels**.
1. From the dropdown list, select the labels to add.
1. Select any area outside the dropdown list.

## Add an objective to a milestone

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

{{< /history >}}

You can add an objective to a [milestone](project/milestones/_index.md).
You can see the milestone title when you view an objective.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

To add an objective to a milestone:

1. [Open the objective](#view-an-objective) that you want to edit.
1. Next to **Milestone**, select **Add to milestone**.
   If an objective already belongs to a milestone, the dropdown list shows the current milestone.
1. From the dropdown list, select the milestone to be associated with the objective.

## Set progress

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

{{< /history >}}

Show how much of the work needed to achieve an objective is finished.

You can set progress manually on objectives and key results.

When you enter progress for a child item, progress of all parent items in the hierarchy is updated
to the average of the child items' progress.
You can override progress at any level and enter a value manually, but when a child item's progress
value is updated, the automation updates all parents again to show the average.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

To set progress of an objective or key result:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Plan** > **Work items**.
1. [Filter the list of work items](project/issues/managing_issues.md#filter-the-list-of-issues)
   for `Type = Objective` or `Type = Key Result` and select your item.
1. Next to **Progress**, select the text box.
1. Enter a number from 0 to 100.

## Set health status

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

{{< /history >}}

To better track the risk in meeting your goals, you can assign a [health status](project/issues/managing_issues.md#health-status)
to each objective and key result.
You can use health status to signal to others in your organization whether OKRs are progressing
as planned or need attention to stay on schedule.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

To set health status of an OKR:

1. [Open the key result](#view-a-key-result) that you want to edit.
1. Next to **Health status**, select the dropdown list and select the desired health status.

## Promote a key result to an objective

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

{{< /history >}}

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

To promote a key result:

1. [Open the key result](#view-a-key-result).
1. In the upper-right corner, select the vertical ellipsis ({{< icon name="ellipsis_v" >}}).
1. Select **Promote to objective**.

Alternatively, use the [`/promote_to objective` quick action](project/quick_actions.md#promote_to).
