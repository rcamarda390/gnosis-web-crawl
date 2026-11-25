---
title: "GitLab quick actions: move (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/quick_actions
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab quick actions: move (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-quick-actions.md
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-6.md
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-8.md
---

# GitLab quick actions

> Source: https://docs.gitlab.com/user/project/quick_actions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab quick actions: move (cont. 1).

## move (cont. 1)

- The move copies all of the work item's comments to the target, including internal notes.
  Before you move a work item to a location with different access rules, make sure it
  does not contain sensitive data, including in internal notes.
- When no type is provided, the source work item type is preserved. The move
  fails if that type is not available in the target namespace.
- When a type is provided, the work item is converted to that type. The move
  fails if the type is not available in the target namespace.
- The [type:...] value is matched case-insensitively against the names of
  the work item types available in the target namespace.
- The move fails if the resolved type is turned off in the target namespace
  (archived, turned off by an administrator, or not visible in the destination context).
- When moving to the same namespace, the [type:...] argument is validated
  but no conversion is performed. The work item keeps its existing type.
- Basic type conversion between built-in types (for example, Issue, Task,
  Incident) is available on all tiers.
- Custom work item types and per-namespace type visibility are Premium and
  Ultimate features on GitLab.com. If a type is unavailable in the target
  namespace under your subscription, the move fails and the error message
  lists the types you can use.

## page

Start escalations for the incident.

Availability:

- Incident

Parameters:

- <policy name>: The escalation policy name.

Examples:

- Start escalations:

  ```plaintext
  /page "On-call policy"
  ```

## promote_to

Promote a work item to a specified type.

Availability:

- Issue
- Task
- Key Result

Parameters:

- <type>: The type to promote to. Available options:
  - Epic (for issues)
  - Incident (for issues)
  - issue (for tasks)
  - objective (for key results)

Examples:

- Promote issue to epic:

  ```plaintext
  /promote_to Epic
  ```

- Promote task to issue:

  ```plaintext
  /promote_to issue
  ```

- Promote key result to objective:

  ```plaintext
  /promote_to objective
  ```

Additional details:

- For issues, /promote_to_incident is a shortcut for /promote_to Incident.
- To change the type of work items, also use /type.

## promote_to_incident

Promote an issue to an incident.

Availability:

- Issue

Examples:

- Promote to incident:

  ```plaintext
  /promote_to_incident
  ```

Additional details:

- You can also use this quick action when creating a new issue.

## publish

Publish an issue to an associated Status Page.

Availability:

- Issue

Examples:

- Publish to status page:

  ```plaintext
  /publish
  ```

Additional details:

- For more information, see [Status Page](https://docs.gitlab.com/operations/incident_management/status_page.md).

## react

Toggle an emoji reaction.

Availability:

- Epic
- Incident
- Issue
- Merge request

Parameters:

- :emoji:: The emoji to toggle. Must be in the format :emoji_name:.

Examples:

- Toggle a thumbs up reaction:

  ```plaintext
  /react :thumbsup:
  ```

- Toggle a heart reaction:

  ```plaintext
  /react :heart:
  ```

Additional details:

- /award is an alias for /react.

## ready

Set the ready status of a merge request.

Availability:

- Merge request

Examples:

- Mark as ready:

  ```plaintext
  /ready
  ```

Additional details:

- For more information, see [mark merge requests as ready](https://docs.gitlab.com/user/project/merge_requests/drafts.md#mark-merge-requests-as-ready).

## reassign

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/551805) for epics in GitLab 18.2.

Replace current assignees with those specified.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Parameters:

- @user1 @user2: One or more usernames to assign. Usernames must be prefixed with @.

Examples:

- Reassign to a single user:

  ```plaintext
  /reassign @alex
  ```

- Reassign to multiple users:

  ```plaintext
  /reassign @alex @sam
  ```

Additional details:

- To add assignees without replacing the previous ones, use /assign.
- To remove assignees, use /unassign.
- To replace assignees, use /reassign.
