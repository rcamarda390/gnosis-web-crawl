---
title: "Iterations: Create an iteration manually"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group/iterations
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Iterations: Create an iteration manually."
relates_to:
  - by-subject/gitlab/user/gitlab-user-group-iterations.md
  - by-subject/gitlab/user/gitlab-user-group-iterations-3.md
  - by-subject/gitlab/user/gitlab-user-group-iterations-5.md
---

# Iterations

> Source: https://docs.gitlab.com/user/group/iterations · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Iterations: Create an iteration manually.

## Create an iteration manually

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

When an iteration cadence has automatic scheduling turned on, iterations are created on schedule.
If you turn off that option, you can create iterations manually.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for a group.
- There must be at least one iteration cadence in the group and
  automatic scheduling must be turned off for the iteration cadence.

To create an iteration:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Plan > Iterations.
1. To the right of the cadence in which you want to create an iteration, select the vertical ellipsis
    and then select Add iteration.
1. Complete the fields.
1. Select Create iteration. The iteration details page opens.

## Edit an iteration

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for a group.

To edit an iteration:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Plan > Iterations and select an iteration cadence.
1. Select the iteration you want to edit. The iteration details page opens.
1. In the upper-right corner, select the vertical ellipsis and then select Edit.
1. Edit the fields:
   - You can edit Title, Start date, and Due date only if automatic scheduling is turned off for the iteration cadence.
1. Select Save changes.

## Delete an iteration

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for a group.
- Automatic scheduling must be turned off for the iteration cadence.

To delete an iteration:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Plan > Iterations and select an iteration cadence.
1. Select the iteration you want to edit. The iteration details page opens.
1. In the upper-right corner, select the vertical ellipsis and then select Delete.
1. Select Delete.

## Iteration report

You can track the progress of an iteration by reviewing iteration reports.
An iteration report displays a list of all the issues assigned to an iteration and their status.

The report also shows a breakdown of total issues in an iteration.
Open iteration reports show a summary of completed, unstarted, and in-progress issues.
Closed iteration reports show the total number of issues completed by the due date.

## View an iteration report

To view an iteration report:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Plan > Iterations and select an iteration cadence.
1. Select an iteration.
