---
title: "GitLab quick actions: timeline"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/quick_actions
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab quick actions: timeline."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-quick-actions.md
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-10.md
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-12.md
---

# GitLab quick actions

> Source: https://docs.gitlab.com/user/project/quick_actions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab quick actions: timeline.

## timeline

Add a timeline event to an incident.

Availability:

- Incident

Parameters:

- <timeline comment> | <date(YYYY-MM-DD)> <time(HH:MM)>: The timeline comment, date, and time, separated by |.

Examples:

- Add a timeline event:

  ```plaintext
  /timeline DB load spiked | 2022-09-07 09:30
  ```

## title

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

- <new title>: The new title for the work item.

Examples:

- Change title:

  ```plaintext
  /title New title for this item
  ```

## todo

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

## type

Convert a work item to a specified type.

Availability:

- Issue
- Key Result
- Objective
- Task

Parameters:

- <type>: The type to convert to. Available options:
  - issue
  - task
  - objective
  - key result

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

- To convert an issue to an epic or incident, use /promote_to.
- /type Epic also converts an issue to an epic, the same as /promote_to Epic.

## unapprove

Unapprove the merge request.

Availability:

- Merge request

Examples:

- Unapprove a merge request:

  ```plaintext
  /unapprove
  ```

Additional details:

- To approve a merge request, use /approve.

## unassign

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/551805) for epics in GitLab 18.2.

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

- @user1 @user2: Optional. One or more usernames to unassign.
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

- To add assignees, use /assign.
- To replace assignees, use /reassign.

## unassign_reviewer

Remove reviewers.

Availability:

- Merge request

Parameters:

- @user1 @user2: Optional. One or more usernames to remove as reviewers. If not provided, removes all reviewers.
- me: Remove yourself as a reviewer.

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

- /remove_reviewer is an alias for /unassign_reviewer.
- To assign reviewers, use /assign_reviewer.
- To replace reviewers, use /reassign_reviewer.

## unlabel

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

- ~label1 ~label2: Optional. One or more label names to remove. If not provided, removes all labels.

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
- /remove_label is an alias for /unlabel.
- To add labels, use /label.
- To replace labels, use /relabel.
