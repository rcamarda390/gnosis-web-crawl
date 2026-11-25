---
title: "GitLab quick actions: done"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/quick_actions
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab quick actions: done."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-quick-actions.md
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-4.md
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-6.md
---

# GitLab quick actions

> Source: https://docs.gitlab.com/user/project/quick_actions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab quick actions: done.

## done

Mark a to-do item as done.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Examples:

- Mark to-do as done:

  ```plaintext
  /done
  ```

## draft

Set the draft status of a merge request.

Availability:

- Merge request

Examples:

- Mark as draft:

  ```plaintext
  /draft
  ```

Additional details:

- For more information, see [draft status](https://docs.gitlab.com/user/project/merge_requests/drafts.md).

## due

Set the due date.

Availability:

- Epic
- Incident
- Issue
- Task
- Key Result

Parameters:

- <date>: The due date. Examples of valid dates include in 2 days, this Friday, and December 31st.

Examples:

- Set due date to a specific date:

  ```plaintext
  /due December 31st
  ```

- Set due date relative to today:

  ```plaintext
  /due in 2 days
  ```

- Set due date to next Friday:

  ```plaintext
  /due this Friday
  ```

Additional details:

- For more date format examples, see [Chronic examples](https://gitlab.com/gitlab-org/ruby/gems/gitlab-chronic#examples).
- To remove the due date, use /remove_due_date.

## duplicate

Close this item and mark as related to, and a duplicate of, another item.

Availability:

- Epic
- Incident
- Issue

Parameters:

- <item>: The item this is a duplicate of. The value should be in the format of #item, group/project#item, or a URL.

Examples:

- Mark as duplicate:

  ```plaintext
  /duplicate #123
  ```

- Mark as duplicate using a URL:

  ```plaintext
  /duplicate https://gitlab.com/group/project/-/work_items/123
  ```

## epic

Add to an epic as a child item.

Availability:

- Epic
- Issue

Parameters:

- <epic>: The epic to add this item to. The value should be in the format of &epic, #epic, group&epic, group#epic, or a URL to an epic.

Examples:

- Add to an epic by reference:

  ```plaintext
  /epic &123
  ```

- Add to an epic by group and reference:

  ```plaintext
  /epic group&456
  ```

- Add to an epic using a URL:

  ```plaintext
  /epic https://gitlab.com/groups/group/-/epics/123
  ```

Additional details:

- /set_parent behaves the same, but is available for more work item types.

## estimate

Set the time estimate.

Availability:

- Epic
- Incident
- Issue
- Merge request

Parameters:

- <time>: The time estimate. For example, 1mo 2w 3d 4h 5m.

Examples:

- Set time estimate:

  ```plaintext
  /estimate 1mo 2w 3d 4h 5m
  ```

- Set time estimate in hours:

  ```plaintext
  /estimate 8h
  ```

Additional details:

- /estimate_time is an alias for /estimate.
- To remove an estimate, use /remove_estimate.
- For more information, see [time tracking](by-subject/gitlab/user/gitlab-user-project-time-tracking.md).

## health_status

Set the health status.

Availability:

- Epic
- Issue
- Task
- Objective
- Key Result

Parameters:

- <value>: The health status value. Valid options are on_track, needs_attention, and at_risk.

Examples:

- Set health status to on track:

  ```plaintext
  /health_status on_track
  ```

- Set health status to needs attention:

  ```plaintext
  /health_status needs_attention
  ```

- Set health status to at risk:

  ```plaintext
  /health_status at_risk
  ```

Additional details:

- For more information, see [health status](https://docs.gitlab.com/user/project/issues/managing_issues.md#health-status).

## internal_note

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/553068) in GitLab 19.4.

Make a comment an internal note.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Ticket
- Objective
- Key Result

Examples:

- Make a comment an internal note:

  ```plaintext
  This is an internal comment.
  /internal_note
  ```

Additional details:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role.
- You can't use /internal_note in a description, as a reply in a non-internal discussion, or when editing an existing comment.
- You can't convert internal notes to regular comments.
- For more information, see [internal notes](by-subject/gitlab/user/gitlab-user-discussions.md).
