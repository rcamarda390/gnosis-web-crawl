---
title: "GitLab quick actions: `assign`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/quick_actions
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab quick actions: `assign`."
relates_to: ["gitlab-user-project-quick-actions", "gitlab-user-project-quick-actions-3"]
---

# GitLab quick actions

> Source: https://docs.gitlab.com/user/project/quick_actions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab quick actions: `assign`.

## `assign`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/551805) for epics in GitLab 18.2.

{{< /history >}}

Assign one or more users to the work item.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Parameters:

- `@user1 @user2`: One or more usernames to assign. Usernames must be prefixed with `@`.
- `me`: Assign yourself to the work item.

Examples:

- Assign a single user:

  ```plaintext
  /assign @alex
  ```

- Assign multiple users:

  ```plaintext
  /assign @alex @sam
  ```

- Assign yourself:

  ```plaintext
  /assign me
  ```

Additional details:

- On GitLab Premium and Ultimate, you can assign multiple users in a single
  command by separating usernames with spaces.
  On GitLab Free, only one of the specified users is assigned.
  For more information, see [multiple assignees](issues/multiple_assignees_for_issues.md).
- To remove assignees, use [`/unassign`](#unassign).
- To replace assignees, use [`/reassign`](#reassign).

## `assign_reviewer`

Assign one or more users as reviewers, or request a new review from existing reviewers.

Alias for [`/request_review`](#request_review).

Availability:

- Merge request

Parameters:

- `@user1 @user2`: One or more usernames to assign as reviewers. Usernames must be prefixed with `@`.
- `me`: Assign yourself as a reviewer.

Examples:

- Assign a single reviewer:

  ```plaintext
  /assign_reviewer @alex
  ```

- Assign multiple reviewers:

  ```plaintext
  /assign_reviewer @alex @sam
  ```

- Assign yourself as a reviewer:

  ```plaintext
  /assign_reviewer me
  ```

Additional details:

- If the user is not already a reviewer, assigns them as a reviewer.
- If the user is already a reviewer, requests a new review from them (resets their review state and sends notifications).
- You can assign multiple users in a single command by separating usernames with spaces.
- `/reviewer` is also an alias for this command.
- To replace reviewers, use [`/reassign_reviewer`](#reassign_reviewer).
- To remove reviewers, use [`/unassign_reviewer`](#unassign_reviewer).
- For more information, see [`/request_review`](#request_review).

## `award`

Toggle an emoji reaction.

Availability:

- Task
- Objective
- Key Result

Parameters:

- `:emoji:`: The emoji to toggle. Must be in the format `:emoji_name:`.

Examples:

- Toggle a thumbs up reaction:

  ```plaintext
  /award :thumbsup:
  ```

- Toggle a heart reaction:

  ```plaintext
  /award :heart:
  ```

Additional details:

- `/award` is an alias of `/react`.
- For more information, see [emoji reactions](../emoji_reactions.md).

## `blocked_by`

Mark the item as blocked by other items.

Availability:

- Epic
- Incident
- Issue
- Merge request

Parameters:

- `<item1> <item2>`: One or more items that block this item. The value should be in the format of `#item`, `group/project#item`, or the full URL. For merge requests, use `!merge_request`, `group/project!merge_request`, or the merge request URL.

Examples:

- Mark as blocked by a single item:

  ```plaintext
  /blocked_by #123
  ```

- Mark as blocked by multiple items:

  ```plaintext
  /blocked_by #123 group/project#456
  ```

- Mark as blocked by an item using a URL:

  ```plaintext
  /blocked_by https://gitlab.com/group/project/-/work_items/123
  ```

- Mark a merge request as blocked by another merge request:

  ```plaintext
  /blocked_by !456
  ```

Additional details:

- To remove the blocking relationship, use [`/unlink`](#unlink).
- To mark the items as related, none blocking the other, use [`/relate`](#relate).
