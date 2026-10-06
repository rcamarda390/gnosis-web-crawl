---
title: "Iterations: Create an iteration cadence"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group/iterations
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Iterations: Create an iteration cadence."
relates_to: ["gitlab-user-group-iterations", "gitlab-user-group-iterations-3"]
---

# Iterations

> Source: https://docs.gitlab.com/user/group/iterations · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Iterations: Create an iteration cadence.

## Create an iteration cadence

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

{{< /history >}}

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for a group.

To create an iteration cadence:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Plan** > **Iterations**.
1. Select **New iteration cadence**.
1. Enter the title and description of the iteration cadence.

   To manually manage the iteration cadence, clear the **Enable automatic scheduling** checkbox and skip the next step.
1. Complete the required fields to use automatic scheduling.
   - Select the automation start date of the iteration cadence. Iterations are scheduled to
     begin on the same day of the week as the day of the week of the start date.
   - From the **Duration** dropdown list, select how many weeks each iteration should last.
   - From the **Upcoming iterations** dropdown list, select how many future iterations to schedule
     in addition to the current one.
   - Optional. To move incomplete issues to the next iteration, select the **Enable roll over** checkbox.
     At the end of the current iteration, [Automation Bot](#gitlab-automation-bot-user) moves all open
     issues to the next iteration.
     Issues are moved at midnight in the instance time zone (UTC by default).
     Administrators can change the instance time zone.
1. Select **Create cadence**. The cadence list page opens.

To manually manage the created cadence, see [create an iteration manually](#create-an-iteration-manually).

## View the iterations list

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Plan** > **Iterations**.

To view all the iterations in a cadence, ordered by descending date, select that iteration cadence.
From there you can create a new iteration or select an iteration to get a more detailed view.

> [!note]
> If a project has issue tracking
> [turned off](../../project/settings/_index.md#configure-project-features-and-permissions),
> to view the iterations list, enter its URL. To do so, add: `/-/cadences` to your project or group URL.
> For example `https://gitlab.com/gitlab-org/sample-data-templates/sample-gitlab-project/-/cadences`.
> [Issue 339009](https://gitlab.com/gitlab-org/gitlab/-/issues/339009) tracks improving this.
