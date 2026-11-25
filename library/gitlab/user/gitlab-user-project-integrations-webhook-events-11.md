---
title: "Webhook events: object_attributes field (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Webhook events: object_attributes field (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-10.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-12.md
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhook events: object_attributes field (cont. 1).

## object_attributes field (cont. 1)

| Field                           | Type    | Description |
|---------------------------------|---------|-------------|
| action                        | String  | The action that triggered the webhook. For example, open, update, or merge. |
| actioned_at                   | String  | When the action that triggered the webhook occurred. |
| added_lines                   | Integer | Number of lines added by the merge request (EE only). See line counts. |
| approval_rules                | Array   | Array of approval rule objects (EE only). |
| assignee_ids                  | Array   | Array of assignee IDs. |
| author_id                     | Integer | The ID of the merge request author. |
| blocking_discussions_resolved | Boolean | Whether blocking discussions are resolved. |
| changed_lines                 | Integer | Sum of added_lines and deleted_lines (EE only). See line counts. |
| created_at                    | String  | When the merge request was created. |
| deleted_lines                 | Integer | Number of lines removed by the merge request (EE only). See line counts. |
| description                   | String  | The merge request description. |
| detailed_merge_status         | String  | Detailed merge status information. For a list of potential values, see [merge status](https://docs.gitlab.com/api/merge_requests.md#merge-status). |
| draft                         | Boolean | Whether the merge request is a draft. |
| file_count                    | Integer | Number of files changed in the latest diff of the merge request. 0 if the merge request has no diff yet. When the diff exceeds the [diff limits](https://docs.gitlab.com/administration/diff_limits.md), files beyond the limits are not counted. |
| first_contribution            | Boolean | Whether this is the author's first contribution. |
| head_pipeline_id              | Integer | The ID of the head pipeline. |

## object_attributes field (cont. 2)

| Field                           | Type    | Description |
|---------------------------------|---------|-------------|
| human_time_change             | String  | Human-readable time change. |
| human_time_estimate           | String  | Human-readable time estimate. |
| human_total_time_spent        | String  | Human-readable total time spent. |
| id                            | Integer | The merge request ID. |
| iid                           | Integer | The internal ID of the merge request. |
| labels                        | Array   | Array of label objects. |
| last_commit                   | Object  | The last commit object with details. |
| last_edited_at                | String  | When the merge request was last edited. |
| last_edited_by_id             | Integer | The ID of the user who last edited it. |
| merge_commit_sha              | String  | The SHA of the merge commit. |
| merged_at                     | String  | When the merge request was merged. null if not yet merged. |
| merge_error                   | String  | Any merge error message. |
| merge_params                  | Object  | Merge parameters. |
| merge_status                  | String  | Status of the merge request. |
| merge_user_id                 | Integer | The ID of the user who merged it. |
| merge_when_pipeline_succeeds  | Boolean | Whether auto-merge is enabled. |
| milestone_id                  | Integer | The ID of the milestone. |
| oldrev                        | String  | The old commit SHA (only present for push-related events). |
| prepared_at                   | String  | Timestamp of when the merge request was prepared. This field populates one time, after the [preparation steps](https://docs.gitlab.com/api/merge_requests.md#preparation-steps) are complete or scheduled, and is not updated if more changes are added. |
| reviewer_ids                  | Array   | Array of reviewer IDs. |
| source_branch                 | String  | The source branch name. |
