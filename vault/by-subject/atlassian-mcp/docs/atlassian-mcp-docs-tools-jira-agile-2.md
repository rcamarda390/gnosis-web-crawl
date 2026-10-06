---
title: "Jira Agile: Jira Agile (continued 2)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/jira-agile.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Jira Agile: Jira Agile (continued 2)."
relates_to: ["atlassian-mcp-docs-tools-jira-agile"]
---

# Jira Agile

> Source: https://mcp-atlassian.soomiles.com/docs/tools/jira-agile.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Jira Agile: Jira Agile (continued 2).

## Jira Agile (continued 2)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `sprint_id` | `string` | Yes | The id of sprint (e.g., '10001') |
| `name` | `string` | No | (Optional) New name for the sprint |
| `state` | `string` | No | (Optional) New state for the sprint (future\|active\|closed) |
| `start_date` | `string` | No | (Optional) New start date for the sprint |
| `end_date` | `string` | No | (Optional) New end date for the sprint |
| `goal` | `string` | No | (Optional) New goal for the sprint |

***

### Add Issues to Sprint

Add issues to a Jira sprint.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `sprint_id` | `string` | Yes | Sprint ID to add issues to |
| `issue_keys` | `string` | Yes | Comma-separated issue keys (e.g., 'PROJ-1,PROJ-2') |
| **Example:** | | | |

```json theme={null}
{"sprint_id": "42", "issue_keys": "PROJ-1,PROJ-2,PROJ-3"}
```

<Tip>
  Get sprint IDs from `jira_get_sprints_from_board`. Issue keys are validated server-side — invalid keys will cause an error.
</Tip>

***

### Move Issues to Backlog

Move issues to the backlog, removing them from any sprint.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_keys` | `string` | Yes | Comma-separated issue keys (e.g., 'PROJ-1,PROJ-2') |

***

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
