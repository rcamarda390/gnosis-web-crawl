---
title: "Comments and threads: Add an internal note"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/discussions
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Comments and threads: Add an internal note."
relates_to: ["gitlab-user-discussions", "gitlab-user-discussions-3", "gitlab-user-discussions-5"]
---

# Comments and threads

> Source: https://docs.gitlab.com/user/discussions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Comments and threads: Add an internal note.

## Add an internal note

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/538003) for GitLab Wiki in GitLab 18.2.

{{< /history >}}

Use internal notes to protect information added to a public issue, epic, wiki page, or merge request.
Internal notes differ from public comments:

- Only project members with at least the Reporter role can view the internal note.
- You can't convert internal notes to regular comments.
- All replies to internal notes are also internal.
- Internal notes display an **Internal note** badge and are shown in a different
  color than public comments:

![Internal notes](img/add_internal_note_v16_9.png)

Prerequisites:

- You must have the Reporter, Developer, Maintainer, or Owner role for the project.

To add an internal note:

1. On the issue, epic, wiki page, or merge request, in the **Comment** text box, enter a comment.
1. Below the comment, select **Make this an internal note**.
1. Select **Add internal note**.

You can also mark an entire [issue as confidential](../project/issues/confidential_issues.md),
or create [confidential merge requests](../project/merge_requests/confidential.md).

## Show only comments

In discussions with many comments, filter the discussion to show only comments or history of
changes ([system notes](../project/system_notes.md)). System notes include changes to the description, mentions in other GitLab
objects, or changes to labels, assignees, and the milestone.
GitLab saves your preference, and applies it to every issue, merge request, or epic you view.

1. On a merge request, issue, or epic, select the **Overview** tab.
1. On the right side of the page, from the **Sort or filter** dropdown list, select a filter:
   - **Show all activity**: Display all user comments and system notes.
   - **Show comments only**: Display only user comments.
   - **Show history only**: Display only activity notes.

## Change activity sort order

Reverse the default order and interact with the activity feed sorted by most recent items
at the top. GitLab saves your preference in local storage and applies it to every issue,
merge request, or epic you view. Issues and epics share the same sorting preference, while merge requests maintain their own separate preference.

To change the activity sort order:

1. Open an issue, or open the **Overview** tab in a merge request or epic.
1. Scroll down to the **Activity** heading.
1. On the right side of the page, change the sort order:
   - **Issues and epics**: From the **Sort or filter** dropdown list, select **Newest first** or **Oldest first** (default).
   - **Merge requests**: Use the sort direction arrow button to toggle between **Sort direction: Ascending** (oldest first, default) or **Sort direction: Descending** (newest first).

## View description change history

{{< details >}}

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

You can see changes to the description listed in the history.

To compare the changes, select **Compare with previous version**.

## Assign an issue to the commenting user

You can assign an issue to a user who made a comment.

1. In the comment, select the **More Actions** ({{< icon name="ellipsis_v" >}}) menu.
1. Select **Assign to comment author**.
1. To unassign the commenter, select the button again.

## Create a thread by replying to a standard comment

When you reply to a standard comment, you create a thread.

Prerequisites:

- You must have the Guest, Planner, Reporter, Developer, Maintainer, or Owner role.
- You must be in an issue, merge request, or epic. Threads in commits and snippets are not supported.

To create a thread by replying to a comment:

1. In the upper-right corner of the comment, select **Reply to comment** ({{< icon name="reply" >}})
   to display the reply section.
1. Enter your reply.
1. Select **Reply** or **Add comment now** (depending on where in the UI you are replying).

GitLab converts the top comment to a thread.
