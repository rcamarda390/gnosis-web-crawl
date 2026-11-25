---
title: "GitLab quick actions: run_pipeline"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/quick_actions
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab quick actions: run_pipeline."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-quick-actions.md
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-9.md
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-11.md
---

# GitLab quick actions

> Source: https://docs.gitlab.com/user/project/quick_actions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab quick actions: run_pipeline.

## run_pipeline

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/212811) in GitLab 18.7.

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

## set_parent

- Alias /epic for issues [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/514942) in GitLab 17.10.

Set the parent item.

Availability:

- Epic
- Issue
- Task
- Key Result

Parameters:

- <item>: The parent item. The value should be in the format of #IID, reference, or a URL to an item.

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

- For issues, /epic is an alias for /set_parent.
- To remove the parent item, use /remove_parent.

## severity

Set the severity of an incident.

Availability:

- Incident

Parameters:

- <severity>: The severity level. Available options:
  - S1
  - S2
  - S3
  - S4
  - critical
  - high
  - medium
  - low
  - unknown

Examples:

- Set severity to critical:

  ```plaintext
  /severity critical
  ```

- Set severity using S-notation:

  ```plaintext
  /severity S1
  ```

## shrug

Add ¯\_(ツ)_/¯ to the comment.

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

## spend

Add or subtract spent time.

Availability:

- Epic
- Incident
- Issue
- Merge request

Parameters:

- <time>: The time to add or subtract. For example, 1mo 2w 3d 4h 5m. Use a negative value to subtract time.
- [<date>]: Optional. The date that time was spent on.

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

- /spend_time is an alias for /spend.
- To remove time spent, use /remove_time_spent.
- For more information, see [time tracking](by-subject/gitlab/user/gitlab-user-project-time-tracking.md).

## status

Set the status.

Availability:

- Issue
- Task

Parameters:

- <value>: The status value. Available options include status options set for the namespace.

Examples:

- Set status:

  ```plaintext
  /status "In Progress"
  ```

Additional details:

- For more information, see [status](https://docs.gitlab.com/user/work_items/status.md).

## submit_review

Submit a pending [review](https://docs.gitlab.com/user/project/merge_requests/reviews/_index.md#submit-a-review).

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

- Submit review and [request changes](https://docs.gitlab.com/user/project/merge_requests/reviews/_index.md#prevent-merge-when-you-request-changes):

  ```plaintext
  /submit_review requested_changes
  ```

## subscribe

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

- To unsubscribe from notifications, use /unsubscribe.

## tableflip

Add (╯°□°)╯︵ ┻━┻ to the comment.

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

## target_branch

Set the target branch of a merge request.

Availability:

- Merge request

Parameters:

- <local branch name>: The name of the target branch.

Examples:

- Set target branch:

  ```plaintext
  /target_branch main
  ```
