---
title: "GitLab MCP server tools: get_work_item"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: get_work_item."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-30.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-32.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: get_work_item.

## get_work_item

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605882) in GitLab 19.4.
- discussions facet [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/597686) in GitLab 19.5.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/630771) to accept more than one include facet per call in GitLab 19.6.
- [Removed](https://gitlab.com/gitlab-org/gitlab/-/work_items/633053) the mr_page_size and mr_pagination_cursor parameters in favor of related_merge_requests_first and related_merge_requests_after in GitLab 19.7.

This tool is part of the [work_items](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Retrieves a single work item (issue, epic, task, incident, objective, or key result) with its
type, dates, assignees, labels, milestone, and parent. Optionally includes its notes, its
discussions, or the merge requests related to it. Widgets the work item type does not support
are omitted.

## get_work_item (cont. 1)

| Parameter                       | Type    | Required | Description |
|---------------------------------|---------|----------|-------------|
| url                           | string  | No       | GitLab URL of the work item (a /-/work_items/, /-/issues/, or /-/epics/ URL). Provide this, or work_item_iid with group_id or project_id. |
| group_id                      | string  | No       | ID or path of the group. Required if url and project_id are missing. |
| project_id                    | string  | No       | ID or path of the project. Required if url and group_id are missing. |
| work_item_iid                 | integer | No       | Internal ID of the work item. Required if url is missing. |
| include                       | array   | No       | Associated data to return. Any of notes, discussions, or related_merge_requests. You can request several facets in one call. For the newest notes, use notes_last without notes_first or notes_after. |
| notes_first                   | integer | No       | Number of notes to return after the cursor (forward pagination). Default 100, maximum 100. |
| notes_after                   | string  | No       | Cursor for forward pagination of notes. Use pageInfo.endCursor from a previous response. |
| notes_last                    | integer | No       | Number of notes to return before the cursor (backward pagination). Default 100, maximum 100. |
| notes_before                  | string  | No       | Cursor for backward pagination of notes. Use pageInfo.startCursor from a previous response. |
| discussions_first             | integer | No       | Number of discussions to return after the cursor. Default 20, maximum 100. |
| discussions_after             | string  | No       | Cursor for forward pagination of discussions. Use pageInfo.endCursor from a previous response. |
