---
title: "Webhook events: `object_attributes` field (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Webhook events: `object_attributes` field (cont. 1)."
relates_to: ["gitlab-user-project-integrations-webhook-events", "gitlab-user-project-integrations-webhook-events-10", "gitlab-user-project-integrations-webhook-events-12"]
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Webhook events: `object_attributes` field (cont. 1).

## `object_attributes` field (cont. 1)

| Field                           | Type    | Description |
|---------------------------------|---------|-------------|
| `action`                        | String  | The action that triggered the webhook. For example, `open`, `update`, or `merge`. |
| `actioned_at`                   | String  | When the action that triggered the webhook occurred. |
| `approval_rules`                | Array   | Array of approval rule objects (EE only). |
| `assignee_ids`                  | Array   | Array of assignee IDs. |
| `author_id`                     | Integer | The ID of the merge request author. |
| `blocking_discussions_resolved` | Boolean | Whether blocking discussions are resolved. |
| `created_at`                    | String  | When the merge request was created. |
| `description`                   | String  | The merge request description. |
| `detailed_merge_status`         | String  | Detailed merge status information. For a list of potential values, see [merge status](../../../api/merge_requests.md#merge-status). |
| `draft`                         | Boolean | Whether the merge request is a draft. |
| `first_contribution`            | Boolean | Whether this is the author's first contribution. |
| `head_pipeline_id`              | Integer | The ID of the head pipeline. |
| `human_time_change`             | String  | Human-readable time change. |
| `human_time_estimate`           | String  | Human-readable time estimate. |
| `human_total_time_spent`        | String  | Human-readable total time spent. |
| `id`                            | Integer | The merge request ID. |
| `iid`                           | Integer | The internal ID of the merge request. |
| `labels`                        | Array   | Array of label objects. |
| `last_commit`                   | Object  | The last commit object with details. |
| `last_edited_at`                | String  | When the merge request was last edited. |

## `object_attributes` field (cont. 2)

| Field                           | Type    | Description |
|---------------------------------|---------|-------------|
| `last_edited_by_id`             | Integer | The ID of the user who last edited it. |
| `merge_commit_sha`              | String  | The SHA of the merge commit. |
| `merged_at`                     | String  | When the merge request was merged. `null` if not yet merged. |
| `merge_error`                   | String  | Any merge error message. |
| `merge_params`                  | Object  | Merge parameters. |
| `merge_status`                  | String  | Status of the merge request. |
| `merge_user_id`                 | Integer | The ID of the user who merged it. |
| `merge_when_pipeline_succeeds`  | Boolean | Whether auto-merge is enabled. |
| `milestone_id`                  | Integer | The ID of the milestone. |
| `oldrev`                        | String  | The old commit SHA (only present for push-related events). |
| `prepared_at`                   | String  | Timestamp of when the merge request was prepared. This field populates one time, only after all the [preparation steps](../../../api/merge_requests.md#preparation-steps) complete, and is not updated if more changes are added. |
| `reviewer_ids`                  | Array   | Array of reviewer IDs. |
| `source_branch`                 | String  | The source branch name. |
| `source`                        | Object  | Source project details. For example, name and description. |
| `source_project_id`             | Integer | The ID of the source project. |
| `squash_commit_sha`             | String  | The SHA of the squash commit. Only present when the merge request is merged with squash. |
| `state_id`                      | Integer | The state ID (`1`: opened, `2`: closed, `3`: merged, `4`:locked). |
| `state`                         | String  | The state of the merge request (`opened`, `closed`, `merged`, `locked`). |
