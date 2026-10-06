---
title: "Confluence Comments & Labels: Confluence Comments & Labels (continued 2)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/confluence-comments.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Confluence Comments & Labels: Confluence Comments & Labels (continued 2)."
relates_to: ["atlassian-mcp-docs-tools-confluence-comments"]
---

# Confluence Comments & Labels

> Source: https://mcp-atlassian.soomiles.com/docs/tools/confluence-comments.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Confluence Comments & Labels: Confluence Comments & Labels (continued 2).

## Confluence Comments & Labels (continued 2)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `page_id` | `string` | Yes | Confluence content ID to label. For pages/blogs: numeric ID (e.g., '123456789'). For attachments: ID with 'att' prefix (e.g., 'att123456789'). Use get\_attachments to find attachment IDs. |
| `name` | `string` | Yes | Label name to add (lowercase, no spaces). Examples: 'draft', 'reviewed', 'confidential', 'v1.0'. Labels help organize and categorize content. |

***

### Get Page Views

Get view statistics for a Confluence page.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `page_id` | `string` | Yes | Confluence page ID (numeric ID, can be found in the page URL). For example, in '[https://example.atlassian.net/wiki/spaces/TEAM/pages/123456789/Page+Title](https://example.atlassian.net/wiki/spaces/TEAM/pages/123456789/Page+Title)', the page ID is '123456789'. |
| `include_title` | `boolean` | No | Whether to fetch and include the page title |
| **Example:** | | | |

```json theme={null}
{"page_id": "12345678", "period": "lastMonth"}
```

<Tip>
  Useful for identifying popular or stale content. Available periods depend on your Confluence analytics configuration.
</Tip>

<Warning>
  Analytics features may require additional permissions on Server/DC.
</Warning>

***

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
