---
title: "Objectives and key results (OKR): Add an objective to a milestone"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/okrs
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Objectives and key results (OKR): Add an objective to a milestone."
relates_to:
  - by-subject/gitlab/user/gitlab-user-okrs.md
  - by-subject/gitlab/user/gitlab-user-okrs-2.md
  - by-subject/gitlab/user/gitlab-user-okrs-4.md
---

# Objectives and key results (OKR)

> Source: https://docs.gitlab.com/user/okrs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Objectives and key results (OKR): Add an objective to a milestone.

## Add an objective to a milestone

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

You can add an objective to a [milestone](by-subject/gitlab/user/gitlab-user-project-milestones.md).
You can see the milestone title when you view an objective.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

To add an objective to a milestone:

1. Open the objective that you want to edit.
1. Next to, select.
   If an objective already belongs to a milestone, the dropdown list shows the current milestone.
1. From the dropdown list, select the milestone to be associated with the objective.

## Set progress

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

Show how much of the work needed to achieve an objective is finished.

You can set progress manually on objectives and key results.

When you enter progress for a child item, progress of all parent items in the hierarchy is updated
to the average of the child items' progress.
You can override progress at any level and enter a value manually, but when a child item's progress
value is updated, the automation updates all parents again to show the average.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

To set progress of an objective or key result:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. [Filter the list of work items](https://docs.gitlab.com/user/project/issues/managing_issues.md#filter-the-list-of-issues)
   for Type = Objective or Type = Key Result and select your item.
1. Next to, select the text box.
1. Enter a number from 0 to 100.

## Set health status

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

To better track the risk in meeting your goals, you can assign a [health status](https://docs.gitlab.com/user/project/issues/managing_issues.md#health-status)
to each objective and key result.
You can use health status to signal to others in your organization whether OKRs are progressing
as planned or need attention to stay on schedule.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

To set health status of an OKR:

1. Open the key result that you want to edit.
1. Next to, select the dropdown list and select the desired health status.

## Promote a key result to an objective

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

To promote a key result:

1. Open the key result.
1. In the upper-right corner, select the vertical ellipsis .
1. Select.

Alternatively, use the [/promote_to objective quick action](by-subject/gitlab/user/gitlab-user-project-quick-actions.md).
