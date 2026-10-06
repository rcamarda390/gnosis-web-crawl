---
title: "GitLab quick actions: `remove_estimate`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/quick_actions
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab quick actions: `remove_estimate`."
relates_to: ["gitlab-user-project-quick-actions", "gitlab-user-project-quick-actions-8", "gitlab-user-project-quick-actions-10"]
---

# GitLab quick actions

> Source: https://docs.gitlab.com/user/project/quick_actions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab quick actions: `remove_estimate`.

## `remove_estimate`

Remove the time estimate.

Availability:

- Epic
- Incident
- Issue
- Merge request

Examples:

- Remove time estimate:

  ```plaintext
  /remove_estimate
  ```

Additional details:

- `/remove_time_estimate` is an alias for `/remove_estimate`.
- To add or replace an estimate, use [`/estimate`](#estimate).

## `remove_iteration`

Remove the iteration.

Availability:

- Incident
- Issue

Examples:

- Remove iteration:

  ```plaintext
  /remove_iteration
  ```

Additional details:

- To set an iteration, use [`/iteration`](#iteration).

## `remove_milestone`

{{< history >}}

- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/329) for epics in GitLab 18.2.

{{< /history >}}

Remove the milestone.

Availability:

- Epic
- Incident
- Issue
- Merge request

Examples:

- Remove milestone:

  ```plaintext
  /remove_milestone
  ```

Additional details:

- To set the milestone, use [`/milestone`](#milestone).

## `remove_parent`

Remove the parent from the item.

Availability:

- Epic
- Issue
- Task
- Key Result

Examples:

- Remove parent:

  ```plaintext
  /remove_parent
  ```

Additional details:

- To set the parent item, use [`/set_parent`](#set_parent).

## `remove_time_spent`

Remove time spent.

Availability:

- Epic
- Incident
- Issue
- Merge request

Examples:

- Remove time spent:

  ```plaintext
  /remove_time_spent
  ```

Additional details:

- To add time spent, use [`/spend`](#spend).

## `remove_zoom`

Remove a Zoom meeting from an issue.

Availability:

- Issue

Examples:

- Remove Zoom meeting:

  ```plaintext
  /remove_zoom
  ```

Additional details:

- To add a Zoom meeting, use [`/zoom`](#zoom).

## `reopen`

Reopen the work item.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Examples:

- Reopen a work item:

  ```plaintext
  /reopen
  ```

Additional details:

- To close a work item, use [`/close`](#close).

## `request_review`

Assign a reviewer or request a new review from one or more users.

Availability:

- Merge request

Parameters:

- `@user1 @user2`: One or more usernames to request a review from. Usernames must be prefixed with `@`.
- `me`: Request a review from yourself.

Examples:

- Request review from a single user:

  ```plaintext
  /request_review @alex
  ```

- Request review from multiple users:

  ```plaintext
  /request_review @alex @sam
  ```

- Request review from yourself:

  ```plaintext
  /request_review me
  ```

Additional details:

- Can also be invoked using [`/assign_reviewer`](#assign_reviewer) or `/reviewer`.
- If the user is not already a reviewer, assigns them as a reviewer.
- If the user is already a reviewer, requests a new review from them (resets their review state and sends notifications).
- For more information, see [request a review](merge_requests/reviews/_index.md#request-a-review).

## `run_pipeline`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/212811) in GitLab 18.7.

{{< /history >}}

Run a new pipeline for the merge request.

Availability:

- Merge request

Examples:

- Run a new pipeline:

  ```plaintext
    /run_pipeline
  ```

Additional details:

- The pipeline is triggered asynchronously and appears shortly after the command is executed.
- You must have permission to create pipelines for the merge request.
- You can combine this with other quick actions. For example, to run a pipeline and set auto-merge:

  ```plaintext
    /run_pipeline
    /merge
  ```

## `set_parent`

{{< history >}}

- Alias `/epic` for issues [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/514942) in GitLab 17.10.

{{< /history >}}

Set the parent item.

Availability:

- Epic
- Issue
- Task
- Key Result

Parameters:

- `<item>`: The parent item. The value should be in the format of `#IID`, reference, or a URL to an item.

Examples:

- Set parent by reference:

  ```plaintext
  /set_parent #123
  ```

- Set parent using a URL:

  ```plaintext
  /set_parent https://gitlab.com/group/project/-/work_items/123
  ```

Additional details:

- For issues, `/epic` is an alias for `/set_parent`.
- To remove the parent item, use [`/remove_parent`](#remove_parent).
