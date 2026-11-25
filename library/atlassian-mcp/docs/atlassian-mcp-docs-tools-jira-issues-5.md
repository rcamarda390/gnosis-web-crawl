---
title: "Jira Issues: Jira Issues (continued 10)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/jira-issues.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Jira Issues: Jira Issues (continued 10)."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-jira-issues.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-jira-issues-4.md
---

# Jira Issues

> Source: https://mcp-atlassian.soomiles.com/docs/tools/jira-issues.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Jira Issues: Jira Issues (continued 10).

## Jira Issues (continued 10)

| Parameter | Type | Required | Description |
| - | - | - | - |
| issue_key | string | Yes | Jira issue key (e.g., 'PROJ-123', 'ACV2-642') |
| expand_fields | boolean | No | Whether to expand transition field metadata. When true, requests required field details (allowed values, schema) for each transition. Defaults to false (lightweight). |

> [!NOTE]
>
> required_fields covers only transition screen fields. Jira workflow validators (e.g. "Time Spent required") are not exposed through the REST API — a transition may still be rejected even when all required_fields are satisfied.

### Get All Projects

Get all Jira projects accessible to the current user.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| include_archived | boolean | No | Whether to include archived projects in the results |

### Get Project Issues

Get all issues for a specific Jira project.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| project_key | string | Yes | Jira project key (e.g., 'PROJ', 'ACV2') |
| limit | integer | No | Maximum number of results (1-50) |
| start_at | integer | No | Starting index for pagination (0-based) |
