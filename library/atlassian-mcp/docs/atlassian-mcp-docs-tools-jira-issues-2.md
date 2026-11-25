---
title: "Jira Issues: Jira Issues (continued 3)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/jira-issues.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Jira Issues: Jira Issues (continued 3)."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-jira-issues.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-jira-issues-3.md
---

# Jira Issues

> Source: https://mcp-atlassian.soomiles.com/docs/tools/jira-issues.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Jira Issues: Jira Issues (continued 3).

## Jira Issues (continued 3)

| Parameter | Type | Required | Description |
| - | - | - | - |
| project_key | string | Yes | The JIRA project key (e.g. 'PROJ', 'DEV', 'ACV2'). This is the prefix of issue keys in your project. Never assume what it might be, always ask the user. |
| summary | string | Yes | Summary/title of the issue |
| issue_type | string | Yes | Issue type (e.g. 'Task', 'Bug', 'Story', 'Epic', 'Subtask'). The available types depend on your project configuration. For subtasks, use 'Subtask' (not 'Sub-task') and include parent in additional\_fields. |
| assignee | string | No | (Optional) Assignee's user identifier (string): Email, display name, or account ID (e.g., '[user@example.com](mailto:user@example.com)', 'John Doe', 'accountid:...') |
| description | string | No | Issue description in Markdown format. On Jira Cloud, use '{expand:Title}...{expand}' for a collapsible section and '{status:color=green\|title=Done}' for an inline status lozenge. |
| components | string | No | (Optional) Comma-separated list of component names to assign (e.g., 'Frontend,API') |
| additional_fields | string | No | (Optional) JSON string of additional fields to set. Examples: - Set priority: {"priority": {"name": "High"}} - Add labels: {"labels": ["frontend", "urgent"]} - Link to parent (for any issue type): {"parent": "PROJ-123"} - Link to epic: {"epicKey": "EPIC-123"} or {"epic_link": "EPIC-123"} - Set Fix Version/s: {"fixVersions": [{"id": "10020"}]} - Custom fields: {"customfield_10010": "value"} |
| Example: | | | |

```json theme={null}
{"project_key": "PROJ", "issue_type": "Task", "summary": "Implement new feature", "description": "## Requirements\n\n- Feature A\n- Feature B"}
```

## Jira Issues (continued 4)

> [!TIP]
>
> Use Markdown in the description — it's automatically converted to ADF (Cloud) or wiki markup (Server/DC). On Jira Cloud, mention users with [~accountid:ACCOUNT_ID] or @[Display Name](accountid:ACCOUNT_ID). Use {expand:Title} and {expand} around content to create a collapsible section on Jira Cloud. For epics, provide epic_name parameter.

> [!WARNING]
>
> Cloud uses ADF format internally (auto-converted from Markdown). Server/DC uses wiki markup.

### Update Issue

Update an issue and optionally transition, comment, and log work.

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:

## Jira Issues (continued 5)

| Parameter | Type | Required | Description |
| - | - | - | - |
| issue_key | string | Yes | Jira issue key (e.g., 'PROJ-123', 'ACV2-642') |
| fields | string | No | JSON string of fields to update. For 'assignee', provide a string identifier (email, name, or accountId). For 'description', provide text in Markdown format; on Jira Cloud, use '{expand:Title}...{expand}' for a collapsible section and '{status:color=green\|title=Done}' for an inline status lozenge. On Jira Cloud only, for 'parent', provide an issue key or {"key": "PROJ-123"} to set the parent, or null to clear it. On Server/DC, clear an Epic Link by updating its custom field directly, such as {"customfield_10014": null}. Example: '{"assignee": "user@example.com", "summary": "New Summary", "description": "## Updated\nMarkdown text"}' |
| additional_fields | string | No | (Optional) JSON string of additional fields to update. Use this for custom fields or more complex updates. Link to epic: {"epicKey": "EPIC-123"} or {"epic_link": "EPIC-123"}. On Jira Cloud, set a parent with {"parent": "PROJ-123"} and clear it with {"parent": null}. On Server/DC, clear an Epic Link by updating its custom field directly, such as {"customfield_10014": null}. |
| components | string | No | (Optional) Comma-separated list of component names (e.g., 'Frontend,API') |
| attachments | string | No | (Optional) JSON string array or comma-separated list of file paths to attach to the issue. Example: '/path/to/file1.txt,/path/to/file2.txt' or \['/path/to/file1.txt','/path/to/file2.txt']. Requires the server to be able to read the paths; for remote or containerized servers use 'attachments\_base64' instead. |
