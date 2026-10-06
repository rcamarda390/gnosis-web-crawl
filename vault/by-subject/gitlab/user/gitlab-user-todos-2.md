---
title: "To-Do List: Actions that mark a to-do item as done"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/todos
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use To-Do List: Actions that mark a to-do item as done."
relates_to: ["gitlab-user-todos", "gitlab-user-todos-3"]
---

# To-Do List

> Source: https://docs.gitlab.com/user/todos · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use To-Do List: Actions that mark a to-do item as done.

## Actions that mark a to-do item as done

Various actions on the to-do item object (like issue, merge request, or epic) mark its
corresponding to-do item as done.

To-do items are marked as done if you:

- Add an emoji reaction to the description or comment.
- Add or remove a label.
- Change the assignee.
- Change the milestone.
- Close the to-do item's object.
- Create a comment.
- Edit the description.
- Resolve a design discussion thread.
- Accept or deny a project or group membership request.

To-do items are not marked as done if you:

- Add a linked item (like a linked issue).
- Add a child item (like child epic or task).
- Add time tracking.
- Assign yourself.
- Change the health status of an issue.

If someone else closes or takes action on an issue or epic, your to-do item
remains pending.

When a merge request is merged or closed, to-do items for all users that were
assigned, added as reviewers or approvers, or required to approve are marked as done. This includes to-do items related to failed pipelines.

## Mark a to-do item as done

You can manually mark a to-do item as done.

There are two ways to do this:

- In the To-Do List, to the right of the to-do item, select **Mark as done** ({{< icon name="check" >}}).
- In the upper-right corner of the resource (for example, issue or merge request), select **Mark as done** ({{< icon name="todo-done" >}}).

## Re-add a done to-do item

If you marked a to-do item as done by mistake, you can re-add it from the **Done** tab:

1. In the upper-right corner, select **To-do items** ({{< icon name="task-done" >}}).
1. At the top, select **Done**.
1. Find the to-do item you want to re-add.
1. Next to this to-do item, select **Undo** {{< icon name="redo" >}}.

The to-do item is now visible in the **To Do** tab of the To-Do List.

## Snooze to-do items

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/17712) in GitLab 17.9.

{{< /history >}}

You can snooze to-do items to temporarily hide them from your main To-Do List. You can then focus on more urgent tasks and return to snoozed items later.

To snooze a to-do item:

1. In your To-Do List, next to the to-do item you want to snooze, select Snooze ({{< icon name="clock" >}}).
1. If you wish to snooze the to-do item until a specific time and date, select the
   `Until a specific time and date` option. Otherwise, choose one of the preset snooze durations:
   - For one hour
   - Until later today (4 hours later)
   - Until tomorrow (tomorrow at 8 AM local time)

Snoozed to-do items are removed from your main To-Do List and appear in a separate **Snoozed** tab.

When the snooze period ends, the to-do item automatically returns to your main To-Do List. It appears with an indicator showing when it was originally created.

## View snoozed to-do items

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/17712) in GitLab 17.9.

{{< /history >}}

To view or manage your snoozed to-do items:

1. Go to your To-Do List.
1. At the top of the list, select the Snoozed tab.

From the Snoozed tab, you can:

- View when a snoozed to-do is scheduled to return to your main list.
- Remove the snooze to immediately return an item to your main To-Do List.
- Mark a snoozed to-do as done.

## Bulk edit to-do items

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/16564) in GitLab 17.10.

{{< /history >}}

You can bulk edit your to-do items:

- On the **To Do** tab: Mark to-do items as done or snooze them.
- On the **Snoozed** tab: Mark to-do items as done or remove them.
- On the **Done** tab: Restore to-do items.

To bulk edit to-do items:

1. In your To-Do List:
   - To select individual items, to the left of each item you want to edit, select the checkbox.
   - To select all items on the page, in the upper-left corner, select the **Select all** checkbox.
1. In the upper-right corner, select the desired action.
