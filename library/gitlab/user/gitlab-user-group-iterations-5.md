---
title: "Iterations: Iteration burndown and burnup charts"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group/iterations
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Iterations: Iteration burndown and burnup charts."
relates_to:
  - by-subject/gitlab/user/gitlab-user-group-iterations.md
  - by-subject/gitlab/user/gitlab-user-group-iterations-4.md
---

# Iterations

> Source: https://docs.gitlab.com/user/group/iterations · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Iterations: Iteration burndown and burnup charts.

## Iteration burndown and burnup charts

The iteration report includes [burndown and burnup charts](https://docs.gitlab.com/project/milestones/burndown_and_burnup_charts.md),
similar to how they appear when viewing a [milestone](by-subject/gitlab/user/gitlab-user-project-milestones.md):

- Burndown charts help track completion progress of total scope.
- Burnup charts track the daily total count and weight of issues added to and completed in a given timebox.

#### View iteration charts scoped to subgroups or projects

View burndown and burnup charts for iterations created for a group in any of its
subgroups or projects.
When you do this, the charts only count the issues that belong to the subgroup or project.

For example, suppose a group has two projects named Project 1 and Project 2.
Each project has a single issue assigned to the same iteration from the group.

An iteration report generated for the group shows issue counts for all the group's projects:

- Completed: 0 of 2
- Incomplete: 0 of 2
- Unstarted: 2 of 2
- Burndown chart total issues: 2
- Burnup chart total issues: 2

An iteration report generated for Project 1 shows only issues that belong to this project:

- Completed: 0 of 1
- Incomplete: 0 of 1
- Unstarted: 1 of 1
- Burndown chart total issues: 1
- Burnup chart total issues: 1

## Group issues by label

Group the list of issues by label to view issues that belong to your team, and get a more accurate
understanding of scope attributable to each label.

To group issues by label:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Plan > Iterations and select an iteration cadence.
1. Select an iteration.
1. From the Group by dropdown list, select Label.
1. From the Filter by label dropdown list, select the labels you want to group by.
1. Select any area outside the label dropdown list. The page is now grouped by the selected labels.

## Related topics

- [Add an issue to an iteration](https://docs.gitlab.com/project/issues/managing_issues.md#add-an-issue-to-an-iteration)
- [Tutorial: Use GitLab to run an Agile iteration](https://docs.gitlab.com/tutorials/agile_sprint/_index.md)
