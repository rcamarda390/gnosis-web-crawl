---
title: "Time tracking: Add time spent (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/time_tracking
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Time tracking: Add time spent (cont. 2)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-time-tracking.md
  - by-subject/gitlab/user/gitlab-user-project-time-tracking-2.md
  - by-subject/gitlab/user/gitlab-user-project-time-tracking-4.md
---

# Time tracking

> Source: https://docs.gitlab.com/user/project/time_tracking · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Time tracking: Add time spent (cont. 2).

## Add time spent (cont. 2)

Duplicate time entries from commit SHA changes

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

To subtract time, enter a negative value. For example, /spend -3d removes three
days from the total time spent. You can't go below 0 minutes of time spent,
so if you remove more time than already entered, GitLab ignores the subtraction.

## Delete time spent

A timelog is a single entry of time spent, either positive or negative.

Prerequisites:

- You must be the author of the timelog or have the Maintainer or Owner role for the project.

To delete a timelog, either:

- In the time tracking report, on the right of a timelog entry, select Delete time spent .
- Use the [GraphQL API](https://docs.gitlab.com/api/graphql/reference/mutations.md#timelogdelete).

## Delete all the time spent

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

To delete all the time spent at once, use the [/remove_time_spent quick action](by-subject/gitlab/user/gitlab-user-project-quick-actions.md).

## View an item's time tracking report

To view a time tracking report of time spent on an item:

- In the right sidebar, next to Spent, select the time.

The time tracking report showing individual entries for time spent.

The breakdown of spent time displayed is limited to a maximum of 100 entries.

## Global time tracking report

- Status: Experiment

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/344002) in GitLab 15.11 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named global_time_tracking_report. Disabled by default.
- Enabled on GitLab.com in GitLab 16.5.

> [!flag]
> On GitLab Self-Managed, by default this feature is not available. To make it available, an administrator can [enable the feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named global_time_tracking_report.
> On GitLab.com, this feature is available. On GitLab Dedicated, this feature is not available.
> This feature is not ready for production use.

View a report of time spent in issues, tasks, and merge requests across all of GitLab.

This feature is an [experiment](https://docs.gitlab.com/policy/development_stages_support.md).
If you find a bug, add it to the [feedback issue](https://gitlab.com/gitlab-org/gitlab/-/issues/435222).

To view the global time tracking report:

1. In your browser, enter the global report's URL:
   - For GitLab Self-Managed, add /-/timelogs to your base URL. For example, https://gitlab.example.com/-/timelogs.
   - For GitLab.com, go to <https://gitlab.com/-/timelogs>.
1. Optional. To filter by a specific user, enter their username without the @ symbol.
1. Select start and end dates.
1. Select Run report.

The global time tracking report page showing filters and results for multiple items.
