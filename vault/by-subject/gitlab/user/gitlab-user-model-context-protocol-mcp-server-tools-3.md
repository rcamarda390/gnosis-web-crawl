---
title: "GitLab MCP server tools: `save_merge_request`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `save_merge_request`."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-2", "gitlab-user-model-context-protocol-mcp-server-tools-4"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `save_merge_request`.

## `save_merge_request`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/571243) as `create_merge_request` in GitLab 18.5.
- `assignee_ids`, `reviewer_ids`, `description`, `labels`, and `milestone_id` [added](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/217458) in GitLab 18.8.
- Renamed to `save_merge_request` and extended to update merge requests in GitLab 19.3. The `create_merge_request` and `update_merge_request` names remain as aliases.

{{< /history >}}

Creates or updates a merge request in a GitLab project.
The presence of `merge_request_iid` selects the operation: omit it to create a merge request, or provide it to update an existing one.

## `save_merge_request` (cont. 1)

| Parameter              | Type              | Required | Description |
|------------------------|-------------------|----------|-------------|
| `project_id`           | string            | Yes      | ID or full path of the project. |
| `merge_request_iid`    | integer           | No       | Internal ID of the merge request. Provide to update an existing merge request; omit to create one. |
| `title`                | string            | No       | Title of the merge request. Required when creating. |
| `source_branch`        | string            | No       | Name of the source branch. Required when creating. |
| `target_branch`        | string            | No       | Name of the target branch. Required when creating. |
| `target_project_id`    | integer           | No       | ID of the target project. Applies when creating. |
| `description`          | string            | No       | Description of the merge request. |
| `labels`               | array of strings  | No       | Label names. Replaces all existing labels. Pass an empty array to remove all labels. |
| `add_labels`           | array of strings  | No       | Label names to add. Applies when updating. |
| `remove_labels`        | array of strings  | No       | Label names to remove. Applies when updating. |
| `assignees`            | array of strings  | No       | Usernames to assign. Alternative to `assignee_ids`; provide one. Pass an empty array to remove all assignees. |
| `assignee_ids`         | array of integers | No       | User IDs to assign. Alternative to `assignees`; provide one. Pass an empty array to remove all assignees. |
| `reviewers`            | array of strings  | No       | Usernames to request review from. Alternative to `reviewer_ids`; provide one. Pass an empty array to remove all reviewers. |
| `reviewer_ids`         | array of integers | No       | User IDs to request review from. Alternative to `reviewers`; provide one. Pass an empty array to remove all reviewers. |

## `save_merge_request` (cont. 2)

| Parameter              | Type              | Required | Description |
|------------------------|-------------------|----------|-------------|
| `milestone_id`         | integer           | No       | ID of the milestone. |
| `milestone`            | string            | No       | Title of a project or ancestor-group milestone to assign. Mutually exclusive with `milestone_id`. |
| `remove_source_branch` | boolean           | No       | Remove the source branch when the merge request is merged. |
| `squash`               | boolean           | No       | Squash commits into a single commit when merging. |
| `state_event`          | string            | No       | State transition to perform. One of `close` or `reopen`. Applies when updating. |
| `discussion_locked`    | boolean           | No       | Lock the merge request discussion. Applies when updating. |
| `allow_collaboration`  | boolean           | No       | Allow commits from members who can merge to the target branch. Applies when updating. |

Examples:

```plaintext
Create a merge request in project gitlab-org/gitlab titled "Bug fix broken specs"
from branch "fix/specs-broken" into "master" and enable squash
```

```plaintext
Update merge request 42 in project gitlab-org/gitlab to add the "bug" label and close it
```
