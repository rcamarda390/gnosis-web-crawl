---
title: "To-Do List"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/todos
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use To-Do List."
relates_to: ["gitlab-user-todos-2"]
---

# To-Do List

> Source: https://docs.gitlab.com/user/todos · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use To-Do List.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

Your *To-Do List* is a chronological list of items waiting for your input.
The items are known as *to-do items*.

You can use the To-Do List to track actions
related to the work you do in GitLab. When people contact you or your attention is
needed, a to-do item appears in your To-Do List.

## Access the To-Do List

To access your To-Do List:

In the upper-right corner, select **To-do items** ({{< icon name="task-done" >}}).

### Filter the To-Do List

To filter your To-Do List:

1. Above the list, put your cursor in the text box.
1. Select from one of the predefined filters.
1. Press <kbd>Enter</kbd>.

### Sort the To-Do List

To sort the To-Do List:

1. On the **To Do** tab, in the upper-right corner, select from the options:

   - **Recommended** sorts by the combination of created date and previously snoozed dates, with previously snoozed items at the top.
   - **Updated** sorts by the date the item was most recently updated.
   - **Label priority** sorts [by priorities you've set](project/labels.md#set-label-priority).

1. Optional. Select the sort direction.

> [!note]
> On the **Snoozed** and **Done** tabs, **Recommended** sorts items by their creation date only.

## Actions that create to-do items

{{< history >}}

- Multiple to-do items [enabled on GitLab Self-Managed](https://gitlab.com/gitlab-org/gitlab/-/issues/28355) in GitLab 17.8. Feature flag `multiple_todos` enabled by default.

{{< /history >}}

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

Many to-do items are created automatically.
Some of the actions that add a to-do item to your To-Do List:

- An issue or merge request is assigned to you.
- A merge request review is requested.
- You're mentioned in the description or
  comment of an issue, merge request, or epic.
- You're mentioned in a comment on a commit or design.
- The CI/CD pipeline for your merge request fails.
- An open merge request cannot be merged due to conflict, and one of the
  following is true:
  - You're the author.
  - You're the user that set the merge request to automatically merge after a
    pipeline succeeds.
- A merge request is removed from a [merge train](../ci/pipelines/merge_trains.md), and you're the user that added it.
- A member access request is raised for a group or project you're an owner of.

In GitLab 17.8 and later, you receive a new to-do notification every time someone mentions you, even in the same issue or merge request.

For other actions that create to-do items like assignments or review requests,
you receive only one notification per action type, even if that action occurs multiple times in the same issue or merge request.

To-do items aren't affected by [GitLab notification email settings](profile/notifications.md).
The only exception: If your notification setting is set to **Custom** and **Merge request you're eligible to approve is created** is
selected, you get a to-do item when you are eligible to approve a merge request.

## Create a to-do item

You can manually add an item to your To-Do List.

1. Go to your:

   - Issue
   - Merge request
   - Epic
   - Design
   - Incident
   - Objective or key result
   - Task

1. In the upper-right corner, select **Add a to-do item** ({{< icon name="todo-add" >}}).

### Create a to-do item by mentioning someone

You can create a to-do item by mentioning someone anywhere except for a code block. Mentioning a user many times in one message only creates one to-do item.

For example, from the following comment, everyone except `frank` gets a to-do item created for them:

````markdown
@alice What do you think? cc: @bob

- @carol can you please have a look?

> @dan what do you think?

Hey @erin, this is what they said:

```
Hi, please message @frank :incoming_envelope:
```
````
