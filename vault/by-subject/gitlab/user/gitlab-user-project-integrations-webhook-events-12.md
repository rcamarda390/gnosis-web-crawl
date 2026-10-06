---
title: "Webhook events: `object_attributes` field (cont. 3)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Webhook events: `object_attributes` field (cont. 3)."
relates_to: ["gitlab-user-project-integrations-webhook-events", "gitlab-user-project-integrations-webhook-events-11", "gitlab-user-project-integrations-webhook-events-13"]
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Webhook events: `object_attributes` field (cont. 3).

## `object_attributes` field (cont. 3)

| Field                           | Type    | Description |
|---------------------------------|---------|-------------|
| `system_action`                 | String  | The system action (only present if `system` is `true`). |
| `system`                        | Boolean | Whether the event was system-initiated. |
| `target_branch`                 | String  | The target branch name. |
| `target_branch_protected`       | Boolean | Whether the target branch is a [protected branch](../repository/branches/protected.md). |
| `target`                        | Object  | Target project details. For example, name and description. |
| `target_project_id`             | Integer | The ID of the target project. |
| `time_change`                   | Integer | Change in time spent in seconds. |
| `time_estimate`                 | Integer | The time estimate in seconds. |
| `title`                         | String  | The merge request title. |
| `total_time_spent`              | Integer | Total time spent in seconds. |
| `updated_at`                    | String  | When the merge request was last updated. |
| `updated_by_id`                 | Integer | The ID of the user who last updated it. |
| `url`                           | String  | The URL to the merge request. |

## `changes` field

The `changes` field contains only the fields that were modified during the action.
Not all fields from `object_attributes` appear in `changes`.

Each changed field follows this format:

```json
{
  "field_name": {
    "previous": "old_value",
    "current": "new_value"
  }
}
```

#### Attributes

- `assignees`
- `blocking_discussions_resolved`
- `description`
- `draft`
- `head_pipeline_id`
- `labels`
- `last_edited_at`
- `last_edited_by_id`
- `merge_commit_sha`
- `merge_error`
- `merge_params`
- `merge_status`
- `merge_user_id`
- `merge_when_pipeline_succeeds`
- `milestone_id`
- `prepared_at`
- `reviewer_ids`
- `reviewers`
- `squash_commit_sha`
- `state_id`
- `target_branch`
- `time_change`
- `time_estimate`
- `title`
- `total_time_spent`
- `updated_at`
- `updated_by_id`

## Merge request action-specific fields

The `object_attributes.oldrev` field is only available for the `update` action when there are actual code changes, such as:

- New code is pushed to the source branch.
- A [suggestion](../merge_requests/reviews/suggestions.md) is applied.

The following example shows an `update` event with `oldrev` (partial payload):

```json
{
  "object_kind": "merge_request",
  "event_type": "merge_request",
  "object_attributes": {
    "action": "update",
    "oldrev": "e59094b8de0f2f91abbe4760a52d9137260252d8"
  }
}
```

## System-initiated merge request events

Some merge request events are triggered automatically by the system, such as when approvals are reset
due to new commit pushes. These system-initiated webhook events are only triggered by push events,
and include more fields in the payload:

- `object_attributes.system`: A boolean field. If `true`, the event was triggered by the system. If `false`, a user action
  triggered the event.
- `object_attributes.system_action`: A string field, present only when `system` is `true`. Provides more context about
  the system action. Available values are:

  - `approvals_reset_on_push`: The project has enabled **Reset approvals on push**, and new commits were pushed.
  - `code_owner_approvals_reset_on_push`: The project has enabled **Selective code owner removals**,
    and Code Owner approvals were reset due to changes in files matching CODEOWNERS rules.
- `object_attributes.action`: For approval reset events, the value is:
  - `unapproved` when the merge request changes from approved to not approved.
  - `unapproval` when an approval is removed without changing the overall approval status.

Other approval reset scenarios do not trigger webhooks.

The following example shows a system-initiated event (partial payload):

```json
{
  "object_kind": "merge_request",
  "event_type": "merge_request",
  "object_attributes": {
    "action": "unapproved",
    "system": true,
    "system_action": "approvals_reset_on_push"
  }
}
```
