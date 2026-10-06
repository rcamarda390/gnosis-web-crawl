---
title: "Jira Issues: Jira Issues (continued 4)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/jira-issues.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Jira Issues: Jira Issues (continued 4)."
relates_to: ["atlassian-mcp-docs-tools-jira-issues", "atlassian-mcp-docs-tools-jira-issues-2", "atlassian-mcp-docs-tools-jira-issues-4"]
---

# Jira Issues

> Source: https://mcp-atlassian.soomiles.com/docs/tools/jira-issues.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Jira Issues: Jira Issues (continued 4).

## Jira Issues (continued 4)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_key` | `string` | Yes | Jira issue key (e.g., 'PROJ-123', 'ACV2-642') |
| `fields` | `string` | No | JSON string of fields to update. For 'assignee', provide a string identifier (email, name, or accountId). For 'description', provide text in Markdown format; on Jira Cloud, use '`{expand:Title}`...`{expand}`' for a collapsible section and '`{status:color=green\|title=Done}`' for an inline status lozenge. On Jira Cloud only, for 'parent', provide an issue key or `{"key": "PROJ-123"}` to set the parent, or null to clear it. On Server/DC, clear an Epic Link by updating its custom field directly, such as `{"customfield_10014": null}`. Example: '`{"assignee": "user@example.com", "summary": "New Summary", "description": "## Updated\nMarkdown text"}`' |
| `additional_fields` | `string` | No | (Optional) JSON string of additional fields to update. Use this for custom fields or more complex updates. Link to epic: `{"epicKey": "EPIC-123"}` or `{"epic_link": "EPIC-123"}`. On Jira Cloud, set a parent with `{"parent": "PROJ-123"}` and clear it with `{"parent": null}`. On Server/DC, clear an Epic Link by updating its custom field directly, such as `{"customfield_10014": null}`. |
| `components` | `string` | No | (Optional) Comma-separated list of component names (e.g., 'Frontend,API') |
| `attachments` | `string` | No | (Optional) JSON string array or comma-separated list of file paths to attach to the issue. Example: '/path/to/file1.txt,/path/to/file2.txt' or \['/path/to/file1.txt','/path/to/file2.txt']. Requires the server to be able to read the paths; for remote or containerized servers use 'attachments\_base64' instead. |

## Jira Issues (continued 5)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `attachments_base64` | `string` | No | (Optional) JSON string array of files to attach as base64-encoded content, without the server reading from disk. Use this when the server cannot access host file paths (e.g. a remote or containerized MCP server). Each entry needs 'filename' and 'content\_base64'. Example: '\[`{"filename": "hello.txt", "content_base64": "SGVsbG8="}`]'. Can be combined with 'attachments'. |
| `transition` | `string` | No | (Optional) Transition name or ID. Transition names are resolved case-insensitively. |
| `comment` | `string` | No | (Optional) Comment text in Markdown format. |
| `comment_visibility` | `string` | No | (Optional) Comment visibility as a JSON string, for example '`{"type":"group","value":"jira-users"}`'. |
| `worklog` | `string` | No | (Optional) Time spent to log, such as '1h 30m'. |
| `worklog_started` | `string` | No | (Optional) ISO datetime when the worklog started. |
| `return_fields` | `string` | No | (Optional) Controls which fields of the updated issue are returned, to reduce response size and token usage. Defaults to '\*all' (the complete issue, which can be very large). TOKEN-SAVING TIP: after an update you usually do NOT need the whole issue back. Pass a comma-separated list of just the field(s) you care about (e.g., 'summary,duedate'), or a single light field such as 'status' for a minimal confirmation - this can cut the response by thousands of tokens. The issue 'key' is always returned regardless. If you later need other fields, fetch them on demand with jira\_get\_issue (which also supports field filtering). Use '\*all' only when you genuinely need the full updated issue. |
| **Example:** | | | |

```json theme={null}
{"issue_key": "PROJ-123", "fields": "{\"summary\": \"Updated title\", \"description\": \"New description\"}", "transition": "Done", "comment": "Completed the work", "worklog": "1h"}
```
