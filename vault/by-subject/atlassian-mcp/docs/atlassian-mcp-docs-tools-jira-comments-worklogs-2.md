---
title: "Jira Comments & Worklogs: Jira Comments & Worklogs (continued 2)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/jira-comments-worklogs.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Jira Comments & Worklogs: Jira Comments & Worklogs (continued 2)."
relates_to: ["atlassian-mcp-docs-tools-jira-comments-worklogs"]
---

# Jira Comments & Worklogs

> Source: https://mcp-atlassian.soomiles.com/docs/tools/jira-comments-worklogs.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Jira Comments & Worklogs: Jira Comments & Worklogs (continued 2).

## Jira Comments & Worklogs (continued 2)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_ids_or_keys` | `string` | Yes | Comma-separated list of Jira issue IDs or keys (e.g. 'PROJ-123,PROJ-124') |
| `fields` | `string` | No | (Optional) Comma-separated list of fields to filter changelogs by (e.g. 'status,assignee'). Default to None for all fields. |
| `limit` | `integer` | No | Maximum number of changelogs to return in result for each issue. Default to -1 for all changelogs. Notice that it only limits the results in the response, the function will still fetch all the data. |
| **Example:** | | | |

```json theme={null}
{"issue_keys": ["PROJ-1", "PROJ-2", "PROJ-3"]}
```

<Tip>
  Efficient for tracking field changes across multiple issues at once. Returns change history for each issue.
</Tip>

<Warning>
  Only available on Jira Cloud.
</Warning>

***

### Get User Profile

Retrieve profile information for a specific Jira user.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `user_identifier` | `string` | Yes | Identifier for the user (e.g., email address '[user@example.com](mailto:user@example.com)', username 'johndoe', account ID 'accountid:...', or key for Server/DC). |

***

### Search Assignable Users

Search Jira users assignable in a given project or issue.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `query` | `string` | Yes | Free-form text to search Jira users by: display name, username, or email substring (e.g. 'Smith', 'jane.doe', '[doe@example.com](mailto:doe@example.com)'). Server-side match is case-insensitive and partial. |
| `project_key` | `string` | No | Project key to scope the search to (e.g. 'DT'). Required if issue\_key is not given. |
| `issue_key` | `string` | No | Issue key to scope the search to (e.g. 'DT-779'). Required if project\_key is not given. |
| `limit` | `integer` | No | Maximum number of users to return (default 20). |

***

### Get Issue Watchers

## Jira Comments & Worklogs (continued 3)

Get the list of watchers for a Jira issue.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_key` | `string` | Yes | Jira issue key (e.g., 'PROJ-123') |

***

### Add Issue Watcher

Add a user as a watcher to a Jira issue.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_key` | `string` | Yes | Jira issue key (e.g., 'PROJ-123') |
| `user_identifier` | `string` | Yes | User to add as watcher. For Jira Cloud, use the account ID. For Jira Server/DC, use the username. |

***

### Remove Issue Watcher

Remove a user from watching a Jira issue.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_key` | `string` | Yes | Jira issue key (e.g., 'PROJ-123') |
| `username` | `string` | No | Username to remove (for Jira Server/DC). |
| `account_id` | `string` | No | Account ID to remove (for Jira Cloud). |

***

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
