---
title: "Jira Search & Fields"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/jira-search-fields.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Jira Search & Fields."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-jira-search-fields-2.md
---

# Jira Search & Fields

> Source: https://mcp-atlassian.soomiles.com/docs/tools/jira-search-fields.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Jira Search & Fields.

> Search issues with JQL, explore fields and field options

### Search Issues

Search Jira issues using JQL (Jira Query Language).

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| jql | string | Yes | JQL query string (Jira Query Language). Examples: - Find Epics: "issuetype = Epic AND project = PROJ" - Find issues in Epic: "parent = PROJ-123" - Find by status: "status = 'In Progress' AND project = PROJ" - Find by assignee: "assignee = currentUser()" - Find recently updated: "updated >= -7d AND project = PROJ" - Find by label: "labels = frontend AND project = PROJ" - Find by priority: "priority = High AND project = PROJ" |
| fields | string | No | (Optional) Comma-separated fields to return in the results. Use '\*all' for all fields, or specify individual fields like 'summary,status,assignee,priority' |
| limit | integer | No | Maximum number of results (1-50) |
| start_at | integer | No | Starting index for pagination (0-based) |
| projects_filter | string | No | (Optional) Comma-separated list of project keys to filter results by. Overrides the environment variable JIRA\_PROJECTS\_FILTER if provided. |
| expand | string | No | (Optional) fields to expand. Examples: 'renderedFields', 'transitions', 'changelog' |
| page_token | string | No | (Optional) Pagination token from a previous search result. Cloud only — Server/DC uses start\_at for pagination. |
| use_display_names | boolean | No | When true, custom field keys in the output use human-readable display names (e.g. 'Story Points') instead of opaque IDs (e.g. 'customfield\_10243'). The 'names' expansion is added automatically. Standard fields are unaffected. |
| Example: | | | |

```json theme={null}
{"jql": "project = PROJ AND status = 'In Progress' ORDER BY updated DESC", "limit": 20}
```

## Jira Search & Fields (continued 1)

> [!TIP]
>
> Always use ORDER BY for deterministic results. Use fields parameter to limit returned data for faster queries. Every issue in the response includes browse_url, a direct link to that issue in the Jira web UI.
>
> Set use_display_names: true to get human-readable keys for custom fields instead of opaque IDs like customfield_XXXXX. If a display name conflicts with another output key, that custom field keeps its raw ID so no value is lost.
>
> Cloud supports cursor-based pagination via page_token for deterministic results across large datasets. Continue by passing the response's next_page_token back as page_token; Server/DC uses start_at instead.
>
> The environment system field is returned (as plain text; Cloud ADF is converted) when you request it via fields, for example fields: "summary,environment" or fields: "*all". It is not part of the default field set and is omitted when empty.

> [!WARNING]
>
> Some JQL functions (e.g., issueHistory()) are Cloud-only.

### Search Fields

Search Jira fields by keyword with fuzzy match.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| keyword | string | No | Keyword for fuzzy search. If left empty, lists the first 'limit' available fields in their default order. |
| limit | integer | No | Maximum number of results |
| refresh | boolean | No | Whether to force refresh the field list |
| Example: | | | |

```json theme={null}
{"keyword": "story points", "issue_type": "Story", "project_key": "PROJ"}
```

> [!TIP]
>
> Use this to discover custom field IDs before using them in jira_create_issue or jira_update_issue.

### Get Field Options

Get allowed option values for a custom field.

Parameters:
