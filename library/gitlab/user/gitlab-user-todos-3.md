---
title: "To-Do List: Snooze to-do items"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/todos
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use To-Do List: Snooze to-do items."
relates_to:
  - by-subject/gitlab/user/gitlab-user-todos.md
  - by-subject/gitlab/user/gitlab-user-todos-2.md
---

# To-Do List

> Source: https://docs.gitlab.com/user/todos · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use To-Do List: Snooze to-do items.

## Snooze to-do items

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/17712) in GitLab 17.9.

You can snooze to-do items to temporarily hide them from your main To-Do List. You can then focus on more urgent tasks and return to snoozed items later.

To snooze a to-do item:

1. In your To-Do List, next to the to-do item you want to snooze, select Snooze .
1. If you wish to snooze the to-do item until a specific time and date, select the
   Until a specific time and date option. Otherwise, choose one of the preset snooze durations:
   - For one hour
   - Until later today (4 hours later)
   - Until tomorrow (tomorrow at 8 AM local time)

Snoozed to-do items are removed from your main To-Do List and appear in a separate Snoozed tab.

When the snooze period ends, the to-do item automatically returns to your main To-Do List. It appears with an indicator showing when it was originally created.

## View snoozed to-do items

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/17712) in GitLab 17.9.

To view or manage your snoozed to-do items:

1. Go to your To-Do List.
1. At the top of the list, select the Snoozed tab.

From the Snoozed tab, you can:

- View when a snoozed to-do is scheduled to return to your main list.
- Remove the snooze to immediately return an item to your main To-Do List.
- Mark a snoozed to-do as done.

## Bulk edit to-do items

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/16564) in GitLab 17.10.

You can bulk edit your to-do items:

- On the To Do tab: Mark to-do items as done or snooze them.
- On the Snoozed tab: Mark to-do items as done or remove them.
- On the Done tab: Restore to-do items.

To bulk edit to-do items:

1. In your To-Do List:
   - To select individual items, to the left of each item you want to edit, select the checkbox.
   - To select all items on the page, in the upper-left corner, select the Select all checkbox.
1. In the upper-right corner, select the desired action.

## How a user's To-Do List is affected when their access changes

For security reasons, GitLab deletes to-do items when a user no longer has access to a related resource.
For example, if the user no longer has access to an issue, merge request, epic, project, or group,
GitLab deletes the related to-do items.

This process occurs in the hour after their access changes. Deletion is delayed to
prevent data loss, in case the user's access was accidentally revoked.

## Related topics

- [Issues](https://docs.gitlab.com/user/project/issues/_index.md)
- [Merge requests](by-subject/gitlab/user/gitlab-user-project-merge-requests.md)
- [Epics](https://docs.gitlab.com/user/group/epics/_index.md)
- [Designs](https://docs.gitlab.com/user/project/issues/design_management.md)
- [Incidents](https://docs.gitlab.com/operations/incident_management/incidents.md)
- [Objective or key results](by-subject/gitlab/user/gitlab-user-okrs.md)
- [Tasks](https://docs.gitlab.com/user/tasks.md)
