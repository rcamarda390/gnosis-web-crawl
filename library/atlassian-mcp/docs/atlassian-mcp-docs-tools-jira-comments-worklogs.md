---
title: "Jira Comments & Worklogs"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/jira-comments-worklogs.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Jira Comments & Worklogs."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-jira-comments-worklogs-2.md
---

# Jira Comments & Worklogs

> Source: https://mcp-atlassian.soomiles.com/docs/tools/jira-comments-worklogs.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Jira Comments & Worklogs.

> Comments, worklogs, changelogs, and user profiles

### Add Comment

Add a comment to a Jira issue.

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| issue_key | string | Yes | Jira issue key (e.g., 'PROJ-123', 'ACV2-642') |
| body | string | Yes | Comment text in Markdown format |
| visibility | string | No | (Optional) Comment visibility as JSON string (e.g. '{"type":"group","value":"jira-users"}') |
| public | boolean | No | (Optional) For JSM customer requests. Set to true for customer-visible comment, false for internal agent-only comment. Posted via the ServiceDesk API as a raw string; Jira Cloud renders it server-side and stores ADF (markdown observed to render on Cloud, without the client-side markdown-to-ADF guarantees of the regular comment path). Cannot be combined with visibility on a request. On an issue that is not a JSM customer request (e.g. a plain Jira Task) this field is ignored and an ordinary comment is posted. If the issue's project is listed in JIRA\_INTERNAL\_ONLY\_PROJECTS, only public=false is accepted on a request — public=true or omitting this field is rejected. |
| Example: | | | |

```json theme={null}
{"issue_key": "PROJ-123", "body": "## Investigation\n\nFound the root cause in module X."}
```

## Jira Comments & Worklogs (continued 1)

> [!TIP]
>
> Supports Markdown formatting. On Jira Cloud, mention users with [~accountid:ACCOUNT_ID] or @[Display Name](accountid:ACCOUNT_ID). Use visibility to restrict a comment to a Jira group or project role. The generated schema lists body, but callers may use comment as an equivalent input alias for the same comment text.
>
> For an ordinary comment, omit public. On a Jira Service Management customer request, setting public sends the comment through the ServiceDesk API: public: false posts an internal (agent-only) note and public: true a customer-visible reply. There is no fallback to the regular comment API if that call fails. On an issue that is not a JSM customer request, public is ignored and an ordinary comment is posted (any visibility restriction applies to it). public cannot be combined with visibility on a request. In a project listed in JIRA_INTERNAL_ONLY_PROJECTS, only public: false is accepted on a request.

### Edit Comment

Edit an existing comment on a Jira issue.

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| issue_key | string | Yes | Jira issue key (e.g., 'PROJ-123', 'ACV2-642') |
| comment_id | string | Yes | The ID of the comment to edit |
| body | string | Yes | Updated comment text in Markdown format |
| visibility | string | No | (Optional) Comment visibility as JSON string (e.g. '{"type":"group","value":"jira-users"}') |

### Get Worklog

Get worklog entries for a Jira issue.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| issue_key | string | Yes | Jira issue key (e.g., 'PROJ-123', 'ACV2-642') |

### Add Worklog

Add a worklog entry to a Jira issue.

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:
