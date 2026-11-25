---
title: "Jira Issues: Jira Issues (continued 8)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/jira-issues.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Jira Issues: Jira Issues (continued 8)."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-jira-issues.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-jira-issues-3.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-jira-issues-5.md
---

# Jira Issues

> Source: https://mcp-atlassian.soomiles.com/docs/tools/jira-issues.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Jira Issues: Jira Issues (continued 8).

## Jira Issues (continued 8)

| Parameter | Type | Required | Description |
| - | - | - | - |
| issue_key | string | Yes | Jira issue key to move (e.g., 'PROJ-123') |
| target_project_key | string | Yes | Key of the target project (e.g., 'OTHERPROJ'). The issue will keep its current issue type and may receive a new key in the target project. |
| Example: | | | |

```json theme={null}
{"issue_key": "PROJ-123", "target_project_key": "OTHERPROJ"}
```

> [!WARNING]
>
> This tool is only available for Jira Cloud. The target project must support the issue's current type. Jira may assign a new issue key in the target project.

### Batch Create Issues

Create multiple Jira issues in a batch.

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| issues | string | Yes | JSON array of issue objects. Each object should contain: - project\_key (required): The project key (e.g., 'PROJ') - summary (required): Issue summary/title - issue\_type (required): Type of issue (e.g., 'Task', 'Bug') - description (optional): Issue description in Markdown format - assignee (optional): Assignee username or email - components (optional): Array of component names Example: \[ {"project_key": "PROJ", "summary": "Issue 1", "issue_type": "Task"}, {"project_key": "PROJ", "summary": "Issue 2", "issue_type": "Bug", "components": ["Frontend"]} ] |
| validate_only | boolean | No | If true, only validates the issues without creating them |

### Transition Issue

Transition a Jira issue to a new status.

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:

## Jira Issues (continued 9)

| Parameter | Type | Required | Description |
| - | - | - | - |
| issue_key | string | Yes | Jira issue key (e.g., 'PROJ-123', 'ACV2-642') |
| transition_id | string | Yes | ID or name of the transition to perform (case-insensitive name match, e.g. 'In Progress', 'Done'). Use the jira\_get\_transitions tool first to see the available transitions for the issue. Example values: '11', '21', '31', 'In Progress' |
| fields | string | No | (Optional) JSON string of fields to update during the transition. Some transitions require specific fields to be set (e.g., resolution). Example: '{"resolution": {"name": "Fixed"}}' |
| comment | string | No | (Optional) Comment to add during the transition in Markdown format. This will be visible in the issue history. Rejected for projects listed in JIRA\_INTERNAL\_ONLY\_PROJECTS (a transition comment may be customer-visible on JSM and cannot be forced internal): transition without a comment, then post an internal note with jira\_add\_comment(public=false). On Jira Cloud, the workflow transition's screen must include a Comment field; if Jira omits the comment, add it separately with jira\_add\_comment. |
| update_data | string | No | (Optional) JSON string of Jira update operations to include in the transition. Use this for worklogs and other transition-time operations. On Jira Cloud, text in comment bodies and worklog comments is treated as Markdown and converted to ADF. Example: '{"worklog": [{"add": {"timeSpent": "1h"}}]}' |
| Example: | | | |

```json theme={null}
{"issue_key": "PROJ-123", "transition_name": "Done", "comment": "Closing as completed"}
```

> [!TIP]
>
> Use jira_get_transitions first to see available transitions for the current issue state.

### Get Transitions

Get available status transitions for a Jira issue.

Parameters:
