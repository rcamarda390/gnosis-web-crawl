---
title: "Jira Issues: Jira Issues (continued 6)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/jira-issues.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Jira Issues: Jira Issues (continued 6)."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-jira-issues.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-jira-issues-2.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-jira-issues-4.md
---

# Jira Issues

> Source: https://mcp-atlassian.soomiles.com/docs/tools/jira-issues.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Jira Issues: Jira Issues (continued 6).

## Jira Issues (continued 6)

| Parameter | Type | Required | Description |
| - | - | - | - |
| attachments_base64 | string | No | (Optional) JSON string array of files to attach as base64-encoded content, without the server reading from disk. Use this when the server cannot access host file paths (e.g. a remote or containerized MCP server). Each entry needs 'filename' and 'content\_base64'. Example: '\[{"filename": "hello.txt", "content_base64": "SGVsbG8="}]'. Can be combined with 'attachments'. |
| transition | string | No | (Optional) Transition name or ID. Transition names are resolved case-insensitively. |
| comment | string | No | (Optional) Comment text in Markdown format. |
| comment_visibility | string | No | (Optional) Comment visibility as a JSON string, for example '{"type":"group","value":"jira-users"}'. |
| worklog | string | No | (Optional) Time spent to log, such as '1h 30m'. |
| worklog_started | string | No | (Optional) ISO datetime when the worklog started. |
| return_fields | string | No | (Optional) Controls which fields of the updated issue are returned, to reduce response size and token usage. Defaults to '\*all' (the complete issue, which can be very large). TOKEN-SAVING TIP: after an update you usually do NOT need the whole issue back. Pass a comma-separated list of just the field(s) you care about (e.g., 'summary,duedate'), or a single light field such as 'status' for a minimal confirmation - this can cut the response by thousands of tokens. The issue 'key' is always returned regardless. If you later need other fields, fetch them on demand with jira\_get\_issue (which also supports field filtering). Use '\*all' only when you genuinely need the full updated issue. |
| Example: | | | |

```json theme={null}
{"issue_key": "PROJ-123", "fields": "{\"summary\": \"Updated title\", \"description\": \"New description\"}", "transition": "Done", "comment": "Completed the work", "worklog": "1h"}
```

## Jira Issues (continued 7)

> [!TIP]
>
> Save response tokens: after an update you rarely need the whole issue back. Set return_fields to only the field(s) you changed (e.g., return_fields: "duedate") — this can cut thousands of tokens. Use *all only when you need the full updated issue.
>
> fields is optional when you only need to transition, comment, or log work. If transition and comment are both provided, the issue is transitioned first and the comment is added separately afterward. Use comment_visibility to restrict the comment's visibility.
>
> Use additional_fields as a JSON string for any field not covered by explicit parameters. On Jira Cloud only, pass {"parent": null} to clear an issue's parent. Jira Server/DC rejects that parent update format; clear an Epic Link there by updating its custom field directly, for example {"customfield_10014": null} using the field ID returned by jira_search_fields.

### Delete Issue

Delete an existing Jira issue.

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| issue_key | string | Yes | Jira issue key (e.g., 'PROJ-123', 'ACV2-642') |

### Assign Issue

Assign a Jira issue to a user using the dedicated assignment endpoint.

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| issue_key | string | Yes | Jira issue key (e.g., 'PROJ-123', 'ACV2-642') |
| assignee | string | No | User identifier (email, display name, account ID, login name, or JIRAUSER key), or a JSON object string from jira\_search\_assignable\_users. Pass null or empty string to unassign. |

### Move Issue to Project

Move a Jira issue to a different project (Jira Cloud only).

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:
