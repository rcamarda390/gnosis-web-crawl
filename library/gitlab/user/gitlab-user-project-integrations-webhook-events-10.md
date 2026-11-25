---
title: "Webhook events: Payload structure"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Webhook events: Payload structure."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-9.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-11.md
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhook events: Payload structure.

## Payload structure

The JSON structure of the webhook payload is consistent across all action types.
The differences are in which fields contain data and whether conditional fields such as oldrev,
system, and system_action are present.

The available values for object_attributes.action in the payload are:

- open: A merge request is created.
- close: A merge request is closed.
- reopen: A closed merge request is reopened.
- update: A merge request is updated. This includes general updates, re-request
  review actions, and setting or canceling auto-merge. Check the changes
  field to determine the specific type of update. When auto-merge is set or
  canceled, the changes field reflects the change to the merge request's
  auto-merge status.
- approval: A user adds their approval.
- approved: A merge request is fully approved by all required approvers.
- unapproval: A user removes their approval, either manually or by the system.
- unapproved: A previously approved merge request loses its approved status,
  either manually or by the system.
- merge: A merge request is merged.

The merge request webhook payload contains these top-level fields:

| Field               | Type   | Description |
|---------------------|--------|-------------|
| object_kind       | String | "merge_request" |
| event_type        | String | "merge_request" |
| user              | Object | User who triggered the event. |
| project           | Object | The target project. |
| object_attributes | Object | Merge request data. |
| changes           | Object | Contains changed attributes during the action. |
| assignees         | Array  | Currently assigned users. |
| reviewers         | Array  | Currently assigned reviewers. |
| labels            | Array  | Label objects. |
| repository        | Object | Deprecated. Use project instead. Repository information. |

## Deprecated fields

The following fields are deprecated and included for backward compatibility only. Use the recommended alternatives instead:

| Deprecated field                     | Recommended alternative |
|--------------------------------------|-------------------------|
| object_attributes.assignee_id      | object_attributes.assignee_ids |
| object_attributes.work_in_progress | object_attributes.draft |
| project.http_url                   | project.git_http_url  |
| project.homepage                   | project.web_url       |
| project.ssh_url                    | project.git_ssh_url   |
| project.url                        | project.git_ssh_url or project.git_http_url |
| repository                         | project               |

## object_attributes field

- actioned_at [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/224849) in GitLab 18.10.
- merged_at [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/235360) in GitLab 19.1.
- target_branch_protected [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/480576) in GitLab 19.2.
- added_lines, deleted_lines, changed_lines, and file_count [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/268317) in GitLab 19.6.

The object_attributes field contains the current state of the merge request.
It includes the following fields:
