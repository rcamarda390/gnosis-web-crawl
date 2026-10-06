---
title: "Time tracking"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/time_tracking
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Time tracking."
relates_to: ["gitlab-user-project-time-tracking-2"]
---

# Time tracking

> Source: https://docs.gitlab.com/user/project/time_tracking · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Time tracking.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

{{< history >}}

- Time tracking for tasks [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/438577) in GitLab 17.0.
- Time tracking for epics [introduced](https://gitlab.com/groups/gitlab-org/-/epics/12396) in GitLab 17.5. [The new look for epics](../group/epics/_index.md#epics-as-work-items) must be turned on.
- Minimum role to add, edit, and remove estimate [changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) from Reporter to Planner in GitLab 17.7.
- Time tracking for epics [generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/468310) in GitLab 18.1.
- The supported total amount of time spent was raised from 1 year to 4 years in GitLab 18.10.

{{< /history >}}

Time tracking helps record and manage time invested in GitLab work items.
Time tracking:

- Records actual time spent on issues, merge requests, epics, and tasks.
- Estimates total time needed for completion.
- Provides detailed reports of time entries.
- Calculates totals using standardized time units.
- Tracks history through quick actions and the UI.

You can see time tracking information in the right sidebar of your work items:

![The time tracking section in the right sidebar of a work item.](img/time_tracking_sidebar_v18_3.png)

Enter and remove time tracking data using [quick actions](quick_actions.md) or the user interface.
Type quick actions on their own lines.
If you use any quick action more than once in a single comment, only its last occurrence is applied.

## Permissions

Different time tracking features are available based on your role:

- To add, edit, and remove estimates, you need the Planner, Reporter, Developer, Maintainer, or Owner role for issues and tasks, or the Developer role for merge requests.
- To add and edit time spent, you need the Planner, Reporter, Developer, Maintainer, or Owner role for the project.
- To delete a time entry, you must be the author or have the Maintainer or Owner role.

## Estimates

The estimate is designed to show the total time needed to complete an item.

You can see the estimated time remaining when you hover over the time tracking information in the right sidebar.

![The estimated time remaining tooltip when hovering over the time tracking section.](img/remaining_time_v18_3.png)

### Add an estimate

Prerequisites:

- In issues, you must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.
- In tasks, you must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.
- In merge requests, you must have the Developer, Maintainer, or Owner role for the project.

To enter an estimate, use the [`/estimate` quick action](quick_actions.md#estimate), followed by the time.

For example, if you need to enter an estimate of 1 month, 2 weeks, 3 days, 4 hours, and 5 minutes,
type `/estimate 1mo 2w 3d 4h 5m`.
Check the [time units you can use](#available-time-units).

An item can have only one estimate.
Every time you enter a new time estimate, it overwrites the previous value.

### Remove an estimate

Prerequisites:

- In issues, you must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.
- In tasks, you must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.
- In merge requests, you must have the Developer, Maintainer, or Owner role for the project.

To remove an estimate entirely, use the [`/remove_estimate` quick action](quick_actions.md#remove_estimate).

## Time spent

As you work, you can log the time you've spent.

Every new time spent entry is added to the current total time spent for the
issue, task, or the merge request.

The total amount of time spent on an issue, task, or merge request cannot exceed 4 years.
