---
title: "To-Do List"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/todos
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use To-Do List."
relates_to:
  - by-subject/gitlab/user/gitlab-user-todos-2.md
---

# To-Do List

> Source: https://docs.gitlab.com/user/todos · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use To-Do List.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Your *To-Do List* is a chronological list of items waiting for your input.
The items are known as *to-do items*.

You can use the To-Do List to track actions
related to the work you do in GitLab. When people contact you or your attention is
needed, a to-do item appears in your To-Do List.

## Access the To-Do List

To access your To-Do List:

In the upper-right corner, select To-do items .

### Filter the To-Do List

To filter your To-Do List:

1. Above the list, put your cursor in the text box.
1. Select from one of the predefined filters.
1. Press <kbd>Enter</kbd>.

### Sort the To-Do List

To sort the To-Do List:

1. On the To Do tab, in the upper-right corner, select from the options:

   - Recommended sorts by the combination of created date and previously snoozed dates, with previously snoozed items at the top.
   - Updated sorts by the date the item was most recently updated.
   - Label priority sorts [by priorities you've set](by-subject/gitlab/user/gitlab-user-project-labels.md).

1. Optional. Select the sort direction.

> [!note]
> On the Snoozed and Done tabs, Recommended sorts items by their creation date only.

### Group the To-Do List

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/261843) in GitLab 19.6 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named todos_grouped_view. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/634772) in GitLab 19.6. Feature flag todos_grouped_view removed.

You can group to-do items by the issue, merge request, or other item they relate to.
Each group lists its to-do items and shows how many there are.

To group the To-Do List:

- On the tab, in the upper-right corner, select.

GitLab saves your choice in your browser for the next time you visit the To-Do List.
To show the to-do items as a list again, select.

Only the to-do items on the current page are grouped.
Other pages might have more to-do items for the same item.

## Actions that create to-do items

- Multiple to-do items [enabled on GitLab Self-Managed](https://gitlab.com/gitlab-org/gitlab/-/issues/28355) in GitLab 17.8. Feature flag multiple_todos enabled by default.
- Multiple to-do items [generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/178897) in GitLab 17.9. Feature flag multiple_todos removed.
- Review to-do items [changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/260625) to one per reviewer in GitLab 19.5.
- To-do items [no longer created](https://gitlab.com/gitlab-org/gitlab/-/work_items/340655) when you assign yourself or request your own review in GitLab 19.6.

Many to-do items are created automatically.
Some of the actions that add a to-do item to your To-Do List:

- Someone else assigns an issue or merge request to you.
- Someone else requests your review on a merge request.
- You're mentioned in the description or
  comment of an issue, merge request, or epic.
- You're mentioned in a comment on a commit or design.
- The CI/CD pipeline for your merge request fails.
- An open merge request cannot be merged due to conflict, and one of the
  following is true:
  - You're the author.
  - You're the user that set the merge request to automatically merge after a
    pipeline succeeds.
- GitLab cancels [auto-merge](https://docs.gitlab.com/user/project/merge_requests/auto_merge.md) on your merge request
  for one of these reasons:
  - Its target branch was merged and deleted.
  - Its target branch has new commits, and you must rebase your merge request.
- A merge request is removed from a [merge train](https://docs.gitlab.com/ci/pipelines/merge_trains.md), and you're the user that added it.
- A member access request is raised for a group or project you're an owner of.

If a flow or external agent assigns you or requests your review, you still get a to-do item, even if you triggered it.

In GitLab 17.8 and later, you receive a new to-do notification every time someone mentions you, even in the same issue or merge request.
