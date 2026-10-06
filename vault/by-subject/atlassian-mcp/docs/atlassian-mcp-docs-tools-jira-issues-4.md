---
title: "Jira Issues: Jira Issues (continued 6)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/jira-issues.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Jira Issues: Jira Issues (continued 6)."
relates_to: ["atlassian-mcp-docs-tools-jira-issues", "atlassian-mcp-docs-tools-jira-issues-3", "atlassian-mcp-docs-tools-jira-issues-5"]
---

# Jira Issues

> Source: https://mcp-atlassian.soomiles.com/docs/tools/jira-issues.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Jira Issues: Jira Issues (continued 6).

## Jira Issues (continued 6)

<Tip>
  Save response tokens: after an update you rarely need the whole issue back. Set `return_fields` to only the field(s) you changed (e.g., `return_fields: "duedate"`) — this can cut thousands of tokens. Use `*all` only when you need the full updated issue.

  `fields` is optional when you only need to transition, comment, or log work. If `transition` and `comment` are both provided, the issue is transitioned first and the comment is added separately afterward. Use `comment_visibility` to restrict the comment's visibility.

  Use `additional_fields` as a JSON string for any field not covered by explicit parameters. On Jira Cloud only, pass `{"parent": null}` to clear an issue's parent. Jira Server/DC rejects that parent update format; clear an Epic Link there by updating its custom field directly, for example `{"customfield_10014": null}` using the field ID returned by `jira_search_fields`.
</Tip>

***

### Delete Issue

Delete an existing Jira issue.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_key` | `string` | Yes | Jira issue key (e.g., 'PROJ-123', 'ACV2-642') |

***

### Assign Issue

Assign a Jira issue to a user using the dedicated assignment endpoint.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_key` | `string` | Yes | Jira issue key (e.g., 'PROJ-123', 'ACV2-642') |
| `assignee` | `string` | No | User identifier (email, display name, account ID, login name, or JIRAUSER key), or a JSON object string from jira\_search\_assignable\_users. Pass null or empty string to unassign. |

***

### Move Issue to Project

Move a Jira issue to a different project (Jira Cloud only).

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**

## Jira Issues (continued 7)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_key` | `string` | Yes | Jira issue key to move (e.g., 'PROJ-123') |
| `target_project_key` | `string` | Yes | Key of the target project (e.g., 'OTHERPROJ'). The issue will keep its current issue type and may receive a new key in the target project. |
| **Example:** | | | |

```json theme={null}
{"issue_key": "PROJ-123", "target_project_key": "OTHERPROJ"}
```

<Warning>
  This tool is only available for Jira Cloud. The target project must support the issue's current type. Jira may assign a new issue key in the target project.
</Warning>

***

### Batch Create Issues

Create multiple Jira issues in a batch.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issues` | `string` | Yes | JSON array of issue objects. Each object should contain: - project\_key (required): The project key (e.g., 'PROJ') - summary (required): Issue summary/title - issue\_type (required): Type of issue (e.g., 'Task', 'Bug') - description (optional): Issue description in Markdown format - assignee (optional): Assignee username or email - components (optional): Array of component names Example: \[ `{"project_key": "PROJ", "summary": "Issue 1", "issue_type": "Task"}`, `{"project_key": "PROJ", "summary": "Issue 2", "issue_type": "Bug", "components": ["Frontend"]}` ] |
| `validate_only` | `boolean` | No | If true, only validates the issues without creating them |

***

### Transition Issue

Transition a Jira issue to a new status.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**
