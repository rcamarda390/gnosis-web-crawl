---
title: "Jira Attachments"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/jira-attachments.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Jira Attachments."
relates_to: []
---

# Jira Attachments

> Source: https://mcp-atlassian.soomiles.com/docs/tools/jira-attachments.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Jira Attachments.

> Download attachments and render issue images

### Download Attachments

Download attachments from a Jira issue.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_key` | `string` | Yes | Jira issue key (e.g., 'PROJ-123', 'ACV2-642') |
| **Example:** | | | |

```json theme={null}
{"issue_key": "PROJ-123"}
```

<Tip>
  Downloads all attachments from the issue. Files larger than 50MB are skipped. Returns base64-encoded content.
</Tip>

***

### Get Issue Images

Get all images attached to a Jira issue as inline image content.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_key` | `string` | Yes | Jira issue key (e.g., 'PROJ-123'). Returns image attachments as inline ImageContent for LLM vision. |

***

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
