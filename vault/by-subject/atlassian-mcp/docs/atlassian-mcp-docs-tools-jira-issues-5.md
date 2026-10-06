---
title: "Jira Issues: Jira Issues (continued 8)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/jira-issues.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Jira Issues: Jira Issues (continued 8)."
relates_to: ["atlassian-mcp-docs-tools-jira-issues", "atlassian-mcp-docs-tools-jira-issues-4"]
---

# Jira Issues

> Source: https://mcp-atlassian.soomiles.com/docs/tools/jira-issues.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Jira Issues: Jira Issues (continued 8).

## Jira Issues (continued 8)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_key` | `string` | Yes | Jira issue key (e.g., 'PROJ-123', 'ACV2-642') |
| `transition_id` | `string` | Yes | ID or name of the transition to perform (case-insensitive name match, e.g. 'In Progress', 'Done'). Use the jira\_get\_transitions tool first to see the available transitions for the issue. Example values: '11', '21', '31', 'In Progress' |
| `fields` | `string` | No | (Optional) JSON string of fields to update during the transition. Some transitions require specific fields to be set (e.g., resolution). Example: '`{"resolution": {"name": "Fixed"}}`' |
| `comment` | `string` | No | (Optional) Comment to add during the transition in Markdown format. This will be visible in the issue history. Rejected for projects listed in JIRA\_INTERNAL\_ONLY\_PROJECTS (a transition comment may be customer-visible on JSM and cannot be forced internal): transition without a comment, then post an internal note with jira\_add\_comment(public=false). On Jira Cloud, the workflow transition's screen must include a Comment field; if Jira omits the comment, add it separately with jira\_add\_comment. |
| **Example:** | | | |

```json theme={null}
{"issue_key": "PROJ-123", "transition_name": "Done", "comment": "Closing as completed"}
```

<Tip>
  Use `jira_get_transitions` first to see available transitions for the current issue state.
</Tip>

***

### Get Transitions

Get available status transitions for a Jira issue.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_key` | `string` | Yes | Jira issue key (e.g., 'PROJ-123', 'ACV2-642') |

***

### Get All Projects

Get all Jira projects accessible to the current user.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `include_archived` | `boolean` | No | Whether to include archived projects in the results |

***

### Get Project Issues

Get all issues for a specific Jira project.

## Jira Issues (continued 9)

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `project_key` | `string` | Yes | Jira project key (e.g., 'PROJ', 'ACV2') |
| `limit` | `integer` | No | Maximum number of results (1-50) |
| `start_at` | `integer` | No | Starting index for pagination (0-based) |

***

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
