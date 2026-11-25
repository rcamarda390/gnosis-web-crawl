---
title: "GitLab MCP server tools: create_issue"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: create_issue."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-3.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-5.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: create_issue.

## create_issue

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/203055) in GitLab 18.4.
- [Unlisted](https://gitlab.com/gitlab-org/gitlab/-/work_items/625129) in GitLab 19.4. Superseded by save_work_item.

This tool is part of the [work_items](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Superseded by save_work_item, which resolves milestone titles and
label names in the same places (the project and its ancestor groups) but is stricter
about names it cannot find: create_issue creates label names that don't exist yet and
silently drops an unknown milestone title, while save_work_item returns an error naming
anything it cannot find. This tool no longer appears in tools/list but remains callable
while callers migrate.

Creates a new issue in a GitLab project.

| Parameter      | Type              | Required | Description |
|----------------|-------------------|----------|-------------|
| id           | string            | Yes      | ID or full path of the project. |
| title        | string            | Yes      | Title of the issue. |
| description  | string            | No       | Description of the issue. |
| assignee_ids | array of integers | No       | Array of IDs of assigned users. |
| milestone_id | integer           | No       | ID of the milestone. |
| labels       | array of strings  | No       | Array of label names. |
| confidential | boolean           | No       | Sets the issue to confidential. Default is false. |
| epic_id      | integer           | No       | ID of the linked epic. |

Example:

```plaintext
Create a new issue titled "Fix login bug" in project 123 with description
"Users cannot log in with special characters in password"
```

## get_issue

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/201838) in GitLab 18.4.
- [Unlisted](https://gitlab.com/gitlab-org/gitlab/-/work_items/628333) in GitLab 19.4. Superseded by get_work_item.

This tool is part of the [work_items](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Superseded by get_work_item, which covers issues and other work item
types. This tool no longer appears in tools/list but remains callable while callers migrate.

Retrieves detailed information about a specific GitLab issue.

| Parameter   | Type    | Required | Description |
|-------------|---------|----------|-------------|
| id        | string  | Yes      | ID or full path of the project. |
| issue_iid | integer | Yes      | Internal ID of the issue. |

Example:

```plaintext
Get details for issue 42 in project 123
```

## save_merge_request

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/571243) as create_merge_request in GitLab 18.5.
- assignee_ids, reviewer_ids, description, labels, and milestone_id [added](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/217458) in GitLab 18.8.
- Renamed to save_merge_request and extended to update merge requests in GitLab 19.3. The create_merge_request and update_merge_request names remain as aliases.

This tool is part of the [merge_requests](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Creates or updates a merge request in a GitLab project.
The presence of merge_request_iid selects the operation: omit it to create a merge request, or provide it to update an existing one.
