---
title: "GitLab MCP server tools"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-2.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated
- Status: Generally available

> [!warning]
> To provide feedback on this feature, leave a comment on [issue 630189](https://gitlab.com/gitlab-org/gitlab/-/issues/630189).

The GitLab MCP server provides a set of tools that integrate with your existing GitLab workflows.
You can use these tools to interact directly with GitLab and perform common GitLab operations.

Each tool belongs to a [toolset](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md), which controls whether
the GitLab MCP server returns it for a given connection. If an agent can't find a tool you expect,
check whether its toolset is enabled.

## Tools by toolset

| Toolset | Tools |
|---------|-------|
| meta | get_mcp_server_version |
| core | get_project, save_project, get_user, get_group, list_groups, list_projects, list_project_members, list_todos, list_user_events, list_milestones, save_note, search, search_labels, semantic_search, get_pages_content |
| merge_requests | save_merge_request, get_merge_request, list_merge_requests, get_merge_request_commits (unlisted, superseded), get_merge_request_diffs (unlisted, superseded), get_merge_request_pipelines (unlisted, superseded), get_merge_request_conflicts (unlisted, superseded), get_merge_request_notes (unlisted, superseded), save_merge_request_review, accept_merge_request, apply_suggestion |
| work_items | get_work_item, get_workitem_notes (unlisted, superseded), get_work_item_types, link_work_items, get_saved_view_work_items, list_work_item_saved_views, save_work_item, list_work_items, create_issue (unlisted, superseded), get_issue (unlisted, superseded) |

## Tools by toolset (cont. 1)

| Toolset | Tools |
|---------|-------|
| repository | add_branch, fork_repository, list_branches, get_repository_file, list_repository_tree, get_commit, list_commits, list_releases, list_tags, add_commit |
| ci | get_pipeline, get_pipeline_jobs (unlisted, superseded), get_job, get_artifact_file, list_pipelines, list_pipeline_schedules, save_pipeline, save_pipeline_job, manage_pipeline (unlisted, superseded) |
| duo_agent_platform | list_duo_agents_and_flows, start_duo_session, list_duo_sessions, get_duo_session, send_duo_session_input |
| wikis | list_wiki_pages, get_wiki_page |
| code_security | list_vulnerabilities, get_vulnerability, save_vulnerability, attach_scan_profile |
| orbit | Orbit tools |
