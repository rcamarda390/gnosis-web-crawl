---
title: "Time tracking: Add time spent (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/time_tracking
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Time tracking: Add time spent (cont. 2)."
relates_to: ["gitlab-user-project-time-tracking", "gitlab-user-project-time-tracking-2", "gitlab-user-project-time-tracking-4"]
---

# Time tracking

> Source: https://docs.gitlab.com/user/project/time_tracking · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Time tracking: Add time spent (cont. 2).

## Add time spent (cont. 2)

**Duplicate time entries from commit SHA changes**

When a commit's SHA changes (for example, after rebasing or amending), GitLab treats it as a new commit for time tracking. This can create duplicate time entries if both the original and new commits are referenced in the issue.

To avoid duplicate time entries when commit SHAs might change:

- Add time directly to the issue using the UI or quick actions instead of commit messages.
- If you must use commit messages for time tracking, add the time only after your branch's history is finalized.
- Before merging, check the issue's time tracking report to identify and remove any potential duplicates.

## Prevent duplicate time tracking in merge requests

When you merge a merge request containing commits with time tracking information, GitLab prevents duplicate time tracking:

- Time is tracked only once per commit, even if the same commit message appears multiple times in the repository history.
- GitLab prevents duplicate time tracking by checking if a time entry with the same commit title and ID already exists for an issue.
- When commits are merged, no additional time is tracked. This prevents double-counting time when feature branches are merged to the default branch.

## Subtract time spent

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

To subtract time, enter a negative value. For example, `/spend -3d` removes three
days from the total time spent. You can't go below 0 minutes of time spent,
so if you remove more time than already entered, GitLab ignores the subtraction.

## Delete time spent

A timelog is a single entry of time spent, either positive or negative.

Prerequisites:

- You must be the author of the timelog or have the Maintainer or Owner role for the project.

To delete a timelog, either:

- In the time tracking report, on the right of a timelog entry, select **Delete time spent** ({{< icon name="remove" >}}).
- Use the [GraphQL API](../../api/graphql/reference/_index.md#mutationtimelogdelete).

## Delete all the time spent

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

To delete all the time spent at once, use the [`/remove_time_spent` quick action](quick_actions.md#remove_time_spent).

## View an item's time tracking report

To view a time tracking report of time spent on an item:

- In the right sidebar, next to **Spent**, select the time.

![The time tracking report showing individual entries for time spent.](img/time_tracking_report_v18_3.png)

The breakdown of spent time displayed is limited to a maximum of 100 entries.
