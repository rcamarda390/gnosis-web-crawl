---
title: "To-Do List: Actions that create to-do items (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/todos
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use To-Do List: Actions that create to-do items (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-todos.md
  - by-subject/gitlab/user/gitlab-user-todos-3.md
---

# To-Do List

> Source: https://docs.gitlab.com/user/todos · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use To-Do List: Actions that create to-do items (cont. 1).

## Actions that create to-do items (cont. 1)

For other actions that create to-do items like assignments or review requests,
you receive only one notification per action type, even if that action occurs multiple times in the same issue or merge request.

When someone reviews your merge request, you receive one to-do item per reviewer.
When the same reviewer reviews it again, their earlier to-do item is marked as done and a new one is created.

To-do items aren't affected by [GitLab notification email settings](https://docs.gitlab.com/user/profile/notifications.md).
The only exception: If your notification setting is set to Custom and Merge request you're eligible to approve is created is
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

1. In the upper-right corner, select Add to To-Do List .

### Create a to-do item by mentioning someone

You can create a to-do item by mentioning someone anywhere except for a code block. Mentioning a user many times in one message only creates one to-do item.

For example, from the following comment, everyone except frank gets a to-do item created for them:

````markdown
@alice What do you think? cc: @bob

- @carol can you please have a look?

> @dan what do you think?

Hey @erin, this is what they said:

```
Hi, please message @frank :incoming_envelope:
```
````

### Create a to-do item for a comment

- Offering: GitLab.com, GitLab Self-Managed
- Status: Beta

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/251726) as a [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta) in GitLab 19.6 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named todo_for_comment. Disabled by default.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

You can add a to-do item for one comment on an issue, merge request, epic, or task.
The to-do item links to the comment.

To create a to-do item for a comment:

1. Go to your issue, merge request, epic, or task.
1. Find the comment.
1. In the upper-right corner of the comment, select .
1. Select.

To mark the to-do item as done from the comment, select >.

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

- In the To-Do List, to the right of the to-do item, select Mark as done .
- In the upper-right corner of the resource (for example, issue or merge request), select Mark as done .

## Re-add a done to-do item

If you marked a to-do item as done by mistake, you can re-add it from the Done tab:

1. In the upper-right corner, select To-do items .
1. At the top, select Done.
1. Find the to-do item you want to re-add.
1. Next to this to-do item, select Undo.

The to-do item is now visible in the To Do tab of the To-Do List.
