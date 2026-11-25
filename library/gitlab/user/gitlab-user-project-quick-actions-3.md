---
title: "GitLab quick actions: blocks"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/quick_actions
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab quick actions: blocks."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-quick-actions.md
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-2.md
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-4.md
---

# GitLab quick actions

> Source: https://docs.gitlab.com/user/project/quick_actions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab quick actions: blocks.

## blocks

Mark the item as blocking other items.

Availability:

- Epic
- Incident
- Issue
- Merge request

Parameters:

- <item1> <item2>: One or more items that this item blocks. The value should be in the format of #item, group/project#item, or the full URL. For merge requests, use !merge_request, group/project!merge_request, or the merge request URL.

Examples:

- Mark as blocking a single item:

  ```plaintext
  /blocks #123
  ```

- Mark as blocking multiple items:

  ```plaintext
  /blocks #123 group/project#456
  ```

- Mark as blocking an item using a URL:

  ```plaintext
  /blocks https://gitlab.com/group/project/-/work_items/123
  ```

- Mark a merge request as blocking another merge request:

  ```plaintext
  /blocks !456
  ```

Additional details:

- To remove the blocking relationship, use /unlink.
- To mark the items as related, none blocking the other, use /relate.

## board_move

Move issue to a column on the board.

Availability:

- Issue

Parameters:

- ~column: The label name of the board column to move the issue to. Must be prefixed with ~.

Examples:

- Move to a column:

  ```plaintext
  /board_move ~"In Progress"
  ```

Additional details:

- The project must have only one issue board.

## checkin_reminder

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/422761) in GitLab 16.4 with flags named okrs_mvc and okr_checkin_reminders. Disabled by default.

Schedule check-in reminders for objectives.

> [!flag]
> The availability of this feature is controlled by a feature flag. For more information, see the history.

Availability:

- Objective

Parameters:

- <cadence>: The reminder cadence. Options are:
  - weekly
  - twice-monthly
  - monthly
  - never (default)

Examples:

- Set weekly reminders:

  ```plaintext
  /checkin_reminder weekly
  ```

- Turn off reminders:

  ```plaintext
  /checkin_reminder never
  ```

Additional details:

- For more information, see [schedule OKR check-in reminders](by-subject/gitlab/user/gitlab-user-okrs.md).

## clear_health_status

Clear the health status.

Availability:

- Epic
- Issue
- Task
- Objective
- Key Result

Examples:

- Clear health status:

  ```plaintext
  /clear_health_status
  ```

Additional details:

- For more information, see [health status](https://docs.gitlab.com/user/project/issues/managing_issues.md#health-status).

## clear_weight

Clear the weight.

Availability:

- Issue
- Task

Examples:

- Clear weight:

  ```plaintext
  /clear_weight
  ```

## clone

Clone the work item to a given group or project.

Availability:

- Epic
- Incident
- Issue

Parameters:

- <path/to/group_or_project>: The path to the target group or project. If not provided, clones to the current project.
- --with_notes: Optional flag to include comments and system notes in the clone.
- [type:<work item type>] (optional): The work item type to use in the target
  namespace. When omitted, the source work item type is preserved.
  Multi-word type names (for example, Key Result) do not need quoting because
  ] terminates the value.

Examples:

- Clone to another project:

  ```plaintext
  /clone group/project
  ```

- Clone to the current project:

  ```plaintext
  /clone
  ```

- Clone with notes:

  ```plaintext
  /clone group/project --with_notes
  ```

- Clone to another project and convert to a specific work item type:

  ```plaintext
  /clone group/project [type:Issue]
  ```

- Clone with a multi-word type name:

  ```plaintext
  /clone group/project [type:Key Result]
  ```

Additional details:
