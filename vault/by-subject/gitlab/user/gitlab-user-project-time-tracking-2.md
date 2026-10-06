---
title: "Time tracking: Add time spent"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/time_tracking
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Time tracking: Add time spent."
relates_to: ["gitlab-user-project-time-tracking", "gitlab-user-project-time-tracking-3"]
---

# Time tracking

> Source: https://docs.gitlab.com/user/project/time_tracking · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Time tracking: Add time spent.

## Add time spent

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

#### Using the user interface

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/150564) in GitLab 17.0. When you don't specify when time was spent, current time is used.

{{< /history >}}

To add a time entry using the user interface:

1. In the **Time tracking** section of the sidebar, select **Add time entry** ({{< icon name="plus" >}}). A dialog opens.
1. Enter:

   - The amount of time spent.
   - Optional. When it was spent. If empty, uses current time.
   - Optional. A summary.

1. Select **Save**.

The **Spent** total in the sidebar is updated and you can view all entries in a [time tracking report](#view-an-items-time-tracking-report).

#### Using a quick action

To enter time spent, use the [`/spend` quick action](quick_actions.md#spend), followed by the time.

For example, if you need
to log 1 month, 2 weeks, 3 days, 4 hours, and 5 minutes, type `/spend 1mo 2w 3d 4h 5m`.
Check the [time units you can use](#available-time-units).

To add a [time tracking report](#view-an-items-time-tracking-report) entry with a note, create a comment
with a description and the quick action.
It then shows in the time tracking report **Summary/Notes** column. For example:

```plaintext
Draft MR and respond to initial comments

/spend 30m
```

To log when time was spent, enter a date after the time, using the `YYYY-MM-DD` format.

For example, to log 1 hour of time spent on 31 January 2021,
enter `/spend 1h 2021-01-31`.

If you type a future date, no time is logged.

#### Using commit messages

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/16543) in GitLab 18.3 with a flag named `commit_time_tracking`. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/215244/) in GitLab 18.7. Feature flag `commit_time_tracking` removed.

{{< /history >}}

## Add time spent (cont. 1)

You can record time spent on issues directly in commit messages. Use this approach to track time as you work, without updating the issue separately.

To add time spent in a commit message, include an issue reference and a time tracking marker in the format `@<time>` with no spaces between time units.

For example:

```plaintext
Fix a bug in the login form #123 @1mo2d3h15m
```

This commit message adds 1 month, 2 days, 3 hours, and 15 minutes of time spent to issue #123.

The time tracking marker must:

- Start with the `@` symbol.
- Be followed immediately by time units with no spaces between them.
- Support the following time units: months (`mo`), days (`d`), hours (`h`), minutes (`m`), and seconds (`s`).
- Use the same [time units](#available-time-units) as regular time tracking.

When you push a commit with time tracking information:

1. GitLab extracts the time spent from the commit message.
1. The time is added to any issues referenced in the same commit message.
1. A system note is added to the issue indicating time was added from a commit.
1. The time tracking entry includes the commit SHA and title as the description.

##### Commit author permissions

Time is added to an issue from a commit message only if the commit author has permission to update the issue:

- The commit author must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project where the issue exists.
- If the author doesn't have sufficient permissions, the time tracking information in their commit is ignored.
- Permission checks use the same rules as regular time tracking.

##### Known issues

**Multiple time amounts in one commit**

When a commit message references multiple issues with different time amounts, only the first time amount is applied to all referenced issues.

For example, this commit message:

```plaintext
Fixes #41 @1h30m and fixes #40 @2h
```

Adds 1h30m to both issue #41 and issue #40. The second time amount (`@2h`) is ignored.
