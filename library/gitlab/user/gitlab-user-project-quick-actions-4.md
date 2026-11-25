---
title: "GitLab quick actions: clone (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/quick_actions
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab quick actions: clone (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-quick-actions.md
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-3.md
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-5.md
---

# GitLab quick actions

> Source: https://docs.gitlab.com/user/project/quick_actions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab quick actions: clone (cont. 1).

## clone (cont. 1)

- Copies as much data as possible as long as the target contains equivalent objects like labels, milestones, or epics.
- Does not copy comments or system notes unless --with_notes is provided as an argument.
  With --with_notes, the clone copies all comments, including internal notes.
- When no type is provided, the source work item type is preserved. The clone
  fails if that type is not available in the target namespace.
- When a type is provided, the work item is converted to that type. The clone
  fails if the type is not available in the target namespace.
- The [type:...] value is matched case-insensitively against the names of
  the work item types available in the target namespace.
- The clone fails if the resolved type is turned off in the target namespace
  (archived, turned off by an administrator, or not visible in the destination context).
- When cloning to the same namespace, the [type:...] argument is validated
  but no conversion is performed. The clone keeps the source work item type.
- Basic type conversion between built-in types (for example, Issue, Task,
  Incident) is available on all tiers.
- Custom work item types and per-namespace type visibility are Premium and
  Ultimate features on GitLab.com. If a type is unavailable in the target
  namespace under your subscription, the clone fails and the error message
  lists the types you can use.

## close

Close the work item.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Examples:

- Close a work item:

  ```plaintext
  /close
  ```

Additional details:

- To reopen a work item, use /reopen.

## confidential

Mark the work item as confidential.

Availability:

- Epic
- Incident
- Issue
- Task
- Objective
- Key Result

Examples:

- Mark as confidential:

  ```plaintext
  /confidential
  ```

Additional details:

- For more information, see [who can see confidential issues](https://docs.gitlab.com/user/project/issues/confidential_issues.md#who-can-see-confidential-issues),
  [OKRs](by-subject/gitlab/user/gitlab-user-okrs.md), or
  [tasks](https://docs.gitlab.com/user/tasks.md#who-can-see-confidential-tasks).
- To make an item not confidential, in the upper-right corner, select More actions and then Turn off confidentiality.

## convert_to_ticket

Convert an issue into a Service Desk ticket.

Availability:

- Incident
- Issue

Parameters:

- <email address>: The email address to associate with the ticket.

Examples:

- Convert to a ticket:

  ```plaintext
  /convert_to_ticket user@example.com
  ```

Additional details:

- This quick action is available only when [Service Desk is set up](https://docs.gitlab.com/user/project/service_desk/configure.md)
  for the project.
  On GitLab Self-Managed, the instance must also have
  [incoming email](https://docs.gitlab.com/administration/incoming_email.md) configured with email sub-addressing or a catch-all mailbox.
- For more information, see [convert a regular issue to a Service Desk ticket](https://docs.gitlab.com/user/project/service_desk/using_service_desk.md#convert-a-regular-issue-to-a-service-desk-ticket).

## copy_metadata

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/509076) in GitLab 17.9 for tasks, objectives, and key results.

Copy labels and milestone from another item.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Parameters:

- <#item>: The item to copy metadata from. For merge requests, use the format !MR_IID. For other items, use #item or a URL.

Examples:

- Copy metadata from an issue:

  ```plaintext
  /copy_metadata #123
  ```

- Copy metadata from a merge request:

  ```plaintext
  /copy_metadata !456
  ```

- Copy metadata from a work item using a URL:

  ```plaintext
  /copy_metadata https://gitlab.com/group/project/-/work_items/123
  ```

Additional details:

- The item you want to copy metadata from must be in the same namespace.

## create_merge_request

Create a new merge request starting from the current issue.

Availability:

- Incident
- Issue
- Task

Parameters:

- <branch name>: The name of the branch to create for the merge request.

Examples:

- Create a merge request:

  ```plaintext
  /create_merge_request fix-bug-123
  ```
