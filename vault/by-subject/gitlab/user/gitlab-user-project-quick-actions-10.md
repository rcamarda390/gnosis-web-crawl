---
title: "GitLab quick actions: `severity`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/quick_actions
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab quick actions: `severity`."
relates_to: ["gitlab-user-project-quick-actions", "gitlab-user-project-quick-actions-9", "gitlab-user-project-quick-actions-11"]
---

# GitLab quick actions

> Source: https://docs.gitlab.com/user/project/quick_actions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab quick actions: `severity`.

## `severity`

Set the severity of an incident.

Availability:

- Incident

Parameters:

- `<severity>`: The severity level. Available options:
  - `S1`
  - `S2`
  - `S3`
  - `S4`
  - `critical`
  - `high`
  - `medium`
  - `low`
  - `unknown`

Examples:

- Set severity to critical:

  ```plaintext
  /severity critical
  ```

- Set severity using S-notation:

  ```plaintext
  /severity S1
  ```

## `shrug`

Add `¯\_(ツ)_/¯` to the comment.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Examples:

- Add shrug:

  ```plaintext
  /shrug
  ```

## `spend`

Add or subtract spent time.

Availability:

- Epic
- Incident
- Issue
- Merge request

Parameters:

- `<time>`: The time to add or subtract. For example, `1mo 2w 3d 4h 5m`. Use a negative value to subtract time.
- `[<date>]`: Optional. The date that time was spent on.

Examples:

- Add spent time:

  ```plaintext
  /spend 1mo 2w 3d 4h 5m
  ```

- Subtract spent time:

  ```plaintext
  /spend -1h 30m
  ```

- Add spent time on a specific date:

  ```plaintext
  /spend 1mo 2w 3d 4h 5m 2018-08-26
  ```

Additional details:

- `/spend_time` is an alias for `/spend`.
- To remove time spent, use [`/remove_time_spent`](#remove_time_spent).
- For more information, see [time tracking](time_tracking.md).

## `status`

Set the status.

Availability:

- Issue
- Task

Parameters:

- `<value>`: The status value. Available options include status options set for the namespace.

Examples:

- Set status:

  ```plaintext
  /status "In Progress"
  ```

Additional details:

- For more information, see [status](../work_items/status.md).

## `submit_review`

Submit a pending [review](merge_requests/reviews/_index.md#submit-a-review).

Availability:

- Merge request

Examples:

- Submit review:

  ```plaintext
  /submit_review
  ```

  ```plaintext
  /submit_review reviewed
  ```

- Submit review and approve:

  ```plaintext
  /submit_review approve
  ```

- Submit review and [request changes](merge_requests/reviews/_index.md#prevent-merge-when-you-request-changes):

  ```plaintext
  /submit_review requested_changes
  ```

## `subscribe`

Subscribe to notifications for a work item.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Examples:

- Subscribe to notifications:

  ```plaintext
  /subscribe
  ```

Additional details:

- To unsubscribe from notifications, use [`/unsubscribe`](#unsubscribe).

## `tableflip`

Add `(╯°□°)╯︵ ┻━┻` to the comment.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Examples:

- Add tableflip:

  ```plaintext
  /tableflip
  ```

## `target_branch`

Set the target branch of a merge request.

Availability:

- Merge request

Parameters:

- `<local branch name>`: The name of the target branch.

Examples:

- Set target branch:

  ```plaintext
  /target_branch main
  ```

## `timeline`

Add a timeline event to an incident.

Availability:

- Incident

Parameters:

- `<timeline comment> | <date(YYYY-MM-DD)> <time(HH:MM)>`: The timeline comment, date, and time, separated by `|`.

Examples:

- Add a timeline event:

  ```plaintext
  /timeline DB load spiked | 2022-09-07 09:30
  ```

## `title`

Change the title.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Parameters:

- `<new title>`: The new title for the work item.

Examples:

- Change title:

  ```plaintext
  /title New title for this item
  ```

## `todo`

Add a to-do item for yourself.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Examples:

- Add to-do:

  ```plaintext
  /todo
  ```

## `type`

Convert a work item to a specified type.

Availability:

- Issue
- Key Result
- Objective
- Task

Parameters:

- `<type>`: The type to convert to. Available options:
  - `issue`
  - `task`
  - `objective`
  - `key result`

Examples:

- Convert to issue:

  ```plaintext
  /type issue
  ```

- Convert to task:

  ```plaintext
  /type task
  ```

Additional details:

- To convert an issue to an epic or incident, use [`/promote_to`](#promote_to).
- `/type Epic` also converts an issue to an epic, the same as `/promote_to Epic`.
