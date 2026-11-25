---
title: "Confluence Comments & Labels"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/confluence-comments.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Confluence Comments & Labels."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-confluence-comments-2.md
---

# Confluence Comments & Labels

> Source: https://mcp-atlassian.soomiles.com/docs/tools/confluence-comments.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Confluence Comments & Labels.

> Comments, labels, and page analytics

### Add Comment

Add a comment to a Confluence page.

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| page_id | string | Yes | The ID of the page to add a comment to |
| body | string | Yes | The comment content. Markdown unless content\_format says otherwise |
| content_format | string | No | (Optional) Format of body. Options: 'markdown' (default) or 'storage' (raw Confluence storage XML). Use 'storage' to insert macros or elements that markdown cannot express. |
| Example: | | | |

```json theme={null}
{"page_id": "12345678", "body": "Great documentation! Consider adding examples for the API section."}
```

> [!TIP]
>
> Supports Markdown formatting. Comments are added to the page's comment section.

### Get Comments

Get comments for a specific Confluence page.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| page_id | string | Yes | Confluence page ID (numeric ID, can be parsed from URL, e.g. from '[https://example.atlassian.net/wiki/spaces/TEAM/pages/123456789/Page+Title](https://example.atlassian.net/wiki/spaces/TEAM/pages/123456789/Page+Title)' -> '123456789') |

> [!NOTE]
>
> Replies include parent_comment_id when Confluence provides the parent thread. Inline comments also include marker_ref, original_selection, and resolution_status when available.

### Reply to Comment

Reply to an existing comment thread on a Confluence page.

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:

## Confluence Comments & Labels (continued 1)

| Parameter | Type | Required | Description |
| - | - | - | - |
| comment_id | string | Yes | The ID of the parent comment to reply to |
| body | string | Yes | The reply content. Markdown unless content\_format says otherwise |
| content_format | string | No | (Optional) Format of body. Options: 'markdown' (default) or 'storage' (raw Confluence storage XML). Use 'storage' to insert macros or elements that markdown cannot express. |
| Example: | | | |

```json theme={null}
{"comment_id": "67890", "body": "Thanks for the feedback! I've updated the section."}
```

> [!TIP]
>
> Get comment IDs from confluence_get_comments. Replies are threaded under the parent comment.

### Get Inline Comments

Get all inline comments for a Confluence page.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| page_id | string | Yes | The ID of the page to get inline comments from |

> [!NOTE]
>
> Each inline comment includes parent_comment_id, marker_ref, original_selection, and resolution_status when Confluence provides those values.

### Add Inline Comment

Add an inline comment anchored to a text selection on a page.

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:
