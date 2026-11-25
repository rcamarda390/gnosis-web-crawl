---
title: "Webhook events: object_attributes field (cont. 3)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Webhook events: object_attributes field (cont. 3)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-11.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-13.md
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhook events: object_attributes field (cont. 3).

## object_attributes field (cont. 3)

| Field                           | Type    | Description |
|---------------------------------|---------|-------------|
| source                        | Object  | Source project details. For example, name and description. |
| source_project_id             | Integer | The ID of the source project. |
| squash_commit_sha             | String  | The SHA of the squash commit. Only present when the merge request is merged with squash. |
| state_id                      | Integer | The state ID (1: opened, 2: closed, 3: merged, 4:locked). |
| state                         | String  | The state of the merge request (opened, closed, merged, locked). |
| system_action                 | String  | The system action (only present if system is true). |
| system                        | Boolean | Whether the event was system-initiated. |
| target_branch                 | String  | The target branch name. |
| target_branch_protected       | Boolean | Whether the target branch is a [protected branch](https://docs.gitlab.com/user/project/repository/branches/protected.md). |
| target                        | Object  | Target project details. For example, name and description. |
| target_project_id             | Integer | The ID of the target project. |
| time_change                   | Integer | Change in time spent in seconds. |
| time_estimate                 | Integer | The time estimate in seconds. |
| title                         | String  | The merge request title. |
| total_time_spent              | Integer | Total time spent in seconds. |
| updated_at                    | String  | When the merge request was last updated. |
| updated_by_id                 | Integer | The ID of the user who last updated it. |
| url                           | String  | The URL to the merge request. |

#### Line counts

The added_lines, deleted_lines, and changed_lines fields:

## object_attributes field (cont. 4)

- Are null until the merge request is merged. GitLab stores the line counts when the
  merge request is merged, to avoid computing them for every event. To get the size of
  an open merge request, use the [merge request diffs API](https://docs.gitlab.com/api/merge_requests.md#list-merge-request-diffs).
- Can be null in the merge event if GitLab cannot compute the line counts in time.
- Exclude files beyond the [diff limits](https://docs.gitlab.com/administration/diff_limits.md).
  For larger diffs, they are lower than the actual size of the merge request.

## changes field

The changes field contains only the fields that were modified during the action.
Not all fields from object_attributes appear in changes.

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

- assignees
- blocking_discussions_resolved
- description
- draft
- head_pipeline_id
- labels
- last_edited_at
- last_edited_by_id
- merge_commit_sha
- merge_error
- merge_params
- merge_status
- merge_user_id
- merge_when_pipeline_succeeds
- milestone_id
- prepared_at
- reviewer_ids
- reviewers
- squash_commit_sha
- state_id
- target_branch
- time_change
- time_estimate
- title
- total_time_spent
- updated_at
- updated_by_id

## Merge request action-specific fields

The object_attributes.oldrev field is only available for the update action when there are actual code changes, such as:

- New code is pushed to the source branch.
- A [suggestion](https://docs.gitlab.com/user/project/merge_requests/reviews/suggestions.md) is applied.

The following example shows an update event with oldrev (partial payload):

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
