---
title: "GitLab MCP server tools: get_wiki_page"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: get_wiki_page."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-41.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-43.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: get_wiki_page.

## get_wiki_page

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/586956) in GitLab 19.7.

This tool is part of the [wikis](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Gets a wiki page, including its content, from a GitLab project or group.

| Parameter          | Type    | Required | Description |
|--------------------|---------|----------|-------------|
| slug             | string  | Yes      | URL slug of the wiki page. |
| project_id       | string  | No       | Full path or numeric ID of the project (for example, gitlab-org/gitlab or 278964). |
| group_id         | string  | No       | Full path or numeric ID of the group (for example, gitlab-org or 9970). |
| offset           | integer | No       | Zero-indexed line to start reading from. Default is 0. |
| limit            | integer | No       | Maximum number of lines to return. Default is 500. Maximum is 2000. |
| line_byte_offset | integer | No       | Byte position in the line at offset where the response starts. Use the value from system_instruction after a long line is cut. |

Provide only one project_id or group_id.

The response contains a metadata object with total_lines, returned_lines, truncated, and size_bytes.
When the response covers only part of the page, system_instruction states the offset to use in the next call.

Each response returns at most 32 KiB of page content.
When a line is longer than 32 KiB, the response ends partway through the line,
and system_instruction states the offset and line_byte_offset to use for the rest of the line.

Example:

```plaintext
Get the home wiki page in gitlab-org/gitlab
```

## semantic_search

- Add-on: GitLab Duo Core, Pro, or Enterprise
- Offering: GitLab.com, GitLab Self-Managed

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/569624) as an [experiment](https://docs.gitlab.com/policy/development_stages_support.md#experiment) in GitLab 18.5 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named code_snippet_search_graphqlapi. Disabled by default.
- Search by project path [added](https://gitlab.com/gitlab-org/gitlab/-/issues/575234) in GitLab 18.6.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/issues/568359) from experiment to [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta) in GitLab 18.7. Feature flag code_snippet_search_graphqlapi removed.
- [Added](https://gitlab.com/gitlab-org/gitlab/-/issues/581105) to the GitLab UI in GitLab 18.7 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named mcp_client. Disabled by default.
- [Updated](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/228569) to use the [REST API](https://docs.gitlab.com/api/search.md#semantic-search) in GitLab 18.11 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named mcp_semantic_code_search_use_rest_api. Disabled by default.
- Using the REST API [generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/239364) in GitLab 19.1. Feature flag mcp_semantic_code_search_use_rest_api removed.
- [Renamed](https://gitlab.com/gitlab-org/gitlab/-/work_items/606755) from semantic_code_search in GitLab 19.4. semantic_code_search continues to work as an alias.
- scope parameter [added](https://gitlab.com/gitlab-org/gitlab/-/work_items/606755) in GitLab 19.4.
- semantic_query parameter [renamed](https://gitlab.com/gitlab-org/gitlab/-/work_items/606755) to q in GitLab 19.4.
- scope parameter [made optional](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/267551) in GitLab 19.6.
- query parameter [added](https://gitlab.com/gitlab-org/gitlab/-/work_items/640148) as an alternative to q in GitLab 19.7.
