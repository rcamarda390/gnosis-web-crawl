---
title: "Jira Issues"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/jira-issues.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Jira Issues."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-jira-issues-2.md
---

# Jira Issues

> Source: https://mcp-atlassian.soomiles.com/docs/tools/jira-issues.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Jira Issues.

> Create, read, update, delete, and transition Jira issues

### Get Issue

Get details of a specific Jira issue.

Parameters:

## Jira Issues (continued 1)

| Parameter | Type | Required | Description |
| - | - | - | - |
| issue_key | string | Yes | Jira issue key (e.g., 'PROJ-123', 'ACV2-642') |
| fields | string | No | (Optional) Comma-separated list of fields to return (e.g., 'summary,status,customfield\_10010'). You may also provide a single field as a string (e.g., 'duedate'). Use '\*all' for all fields (including custom fields), or omit for essential fields only. |
| expand | string | No | (Optional) Fields to expand. Examples: 'renderedFields' (for rendered content), 'transitions' (for available status transitions), 'changelog' (for history) |
| comment_limit | integer | No | Maximum number of comments to include (0 or null for no comments) |
| properties | string | No | (Optional) A comma-separated list of issue properties to return |
| update_history | boolean | No | Whether to update the issue view history for the requesting user |
| include | string | No | (Optional) Comma-separated sections to inline in the response, avoiding extra tool calls. Supported: all, remote\_links, transitions, watchers, changelog, comments, worklogs, epic\_summary. 'epic\_summary' only applies when the issue is an Epic: it adds child-issue aggregations (counts by status, assignee, and type, plus a completion percentage). By default the summary is aggregate-only; set 'epic\_summary\_children=true' to also inline a compact child list. Note: transitions inlined via include are lightweight (no required\_fields). Use jira\_get\_transitions with expand\_fields=true for full field metadata. |
| epic_summary_children | boolean | No | When true and 'epic\_summary' is included on an Epic, also inline a compact list of child issues (key, status, assignee) alongside the aggregates. Ignored unless 'epic\_summary' is requested and the issue is an Epic. |
| max_epic_children | integer | No | Maximum number of child issues to aggregate for 'epic\_summary' (1-500). If the cap is reached the summary sets 'truncated': true. |

## Jira Issues (continued 2)

| Parameter | Type | Required | Description |
| - | - | - | - |
| use_display_names | boolean | No | When true, custom field keys in the output use human-readable display names (e.g. 'Story Points') instead of opaque IDs (e.g. 'customfield\_10243'). The 'names' expansion is added automatically. Standard fields are unaffected. |
| Example: | | | |

```json theme={null}
{"issue_key": "PROJ-123", "fields": "summary,status,assignee", "comment_limit": 5, "include": "remote_links,transitions"}
```

> [!TIP]
>
> Use fields: "*all" to get all fields including custom ones. Use expand: "renderedFields" for rendered HTML content. Use include: "all" to inline common enrichments that otherwise require separate tool calls. The response includes browse_url, a direct link to the issue in the Jira web UI.
>
> Set use_display_names: true to get human-readable keys for custom fields instead of opaque IDs like customfield_XXXXX. If a display name conflicts with another output key, that custom field keeps its raw ID so no value is lost.
>
> The environment system field is returned (as plain text; Cloud ADF is converted) when you request it via fields, for example fields: "summary,environment" or fields: "*all". It is not part of the default field set and is omitted when empty.

> [!WARNING]
>
> Custom field IDs differ between Cloud and Server/DC. Use jira_search_fields to discover field IDs.

### Create Issue

Create a new Jira issue with optional Epic link or parent for subtasks.

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:
