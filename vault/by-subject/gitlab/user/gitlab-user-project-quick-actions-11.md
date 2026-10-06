---
title: "GitLab quick actions: `unapprove`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/quick_actions
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab quick actions: `unapprove`."
relates_to: ["gitlab-user-project-quick-actions", "gitlab-user-project-quick-actions-10", "gitlab-user-project-quick-actions-12"]
---

# GitLab quick actions

> Source: https://docs.gitlab.com/user/project/quick_actions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab quick actions: `unapprove`.

## `unapprove`

Unapprove the merge request.

Availability:

- Merge request

Examples:

- Unapprove a merge request:

  ```plaintext
  /unapprove
  ```

Additional details:

- To approve a merge request, use [`/approve`](#approve).

## `unassign`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/551805) for epics in GitLab 18.2.

{{< /history >}}

Remove assignees.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Parameters:

- `@user1 @user2`: Optional. One or more usernames to unassign.
  If not provided, removes all assignees.

Examples:

- Remove specific assignees:

  ```plaintext
  /unassign @alex @sam
  ```

- Remove all assignees:

  ```plaintext
  /unassign
  ```

Additional details:

- To add assignees, use [`/assign`](#assign).
- To replace assignees, use [`/reassign`](#reassign).

## `unassign_reviewer`

Remove reviewers.

Availability:

- Merge request

Parameters:

- `@user1 @user2`: Optional. One or more usernames to remove as reviewers. If not provided, removes all reviewers.
- `me`: Remove yourself as a reviewer.

Examples:

- Remove specific reviewers:

  ```plaintext
  /unassign_reviewer @alex @sam
  ```

- Remove yourself as a reviewer:

  ```plaintext
  /unassign_reviewer me
  ```

- Remove all reviewers:

  ```plaintext
  /unassign_reviewer
  ```

Additional details:

- `/remove_reviewer` is an alias for `/unassign_reviewer`.
- To assign reviewers, use [`/assign_reviewer`](#assign_reviewer).
- To replace reviewers, use [`/reassign_reviewer`](#reassign_reviewer).

## `unlabel`

Remove labels.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Parameters:

- `~label1 ~label2`: Optional. One or more label names to remove. If not provided, removes all labels.

Examples:

- Remove specific labels:

  ```plaintext
  /unlabel ~bug ~"high priority"
  ```

- Remove all labels:

  ```plaintext
  /unlabel
  ```

Additional details:

- Labels with a space in the name must be in double quotation marks.
- `/remove_label` is an alias for `/unlabel`.
- To add labels, use [`/label`](#label).
- To replace labels, use [`/relabel`](#relabel).

## `unlink`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/481851) in GitLab 17.8 for tasks, objectives, and key results.

{{< /history >}}

Remove a link to another item.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Parameters:

- `<item>`: The item to unlink. The value should be in the format of `#item`, `group/project#item`, or the full URL. For merge requests, use `!merge_request`, `group/project!merge_request`, or the merge request URL.

Examples:

- Unlink an item:

  ```plaintext
  /unlink #123
  ```

- Unlink an item using a URL:

  ```plaintext
  /unlink https://gitlab.com/group/project/-/work_items/123
  ```

- Remove a blocking relationship between merge requests:

  ```plaintext
  /unlink !456
  ```

Additional details:

- To set relationships between items, use [`/relate`](#relate), [`/blocks`](#blocks), or [`/blocked_by`](#blocked_by).

## `unlock`

Unlock the discussions.

Availability:

- Epic
- Issue
- Merge request

Examples:

- Unlock discussions:

  ```plaintext
  /unlock
  ```

Additional details:

- To lock the discussions, use [`/lock`](#lock).

## `unsubscribe`

Unsubscribe from notifications for a work item.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Examples:

- Unsubscribe from notifications:

  ```plaintext
  /unsubscribe
  ```

Additional details:

- To subscribe to notifications, use [`/subscribe`](#subscribe).

## `weight`

Set the weight.

Availability:

- Issue
- Task

Parameters:

- `<value>`: The weight value. Valid values are integers like `0`, `1`, or `2`.

Examples:

- Set weight:

  ```plaintext
  /weight 3
  ```
