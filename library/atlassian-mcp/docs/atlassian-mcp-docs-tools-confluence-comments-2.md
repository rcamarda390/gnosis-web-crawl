---
title: "Confluence Comments & Labels: Confluence Comments & Labels (continued 2)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/confluence-comments.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Confluence Comments & Labels: Confluence Comments & Labels (continued 2)."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-confluence-comments.md
---

# Confluence Comments & Labels

> Source: https://mcp-atlassian.soomiles.com/docs/tools/confluence-comments.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Confluence Comments & Labels: Confluence Comments & Labels (continued 2).

## Confluence Comments & Labels (continued 2)

| Parameter | Type | Required | Description |
| - | - | - | - |
| page_id | string | Yes | The ID of the page to add the inline comment to |
| body | string | Yes | The comment content. Markdown unless content\_format says otherwise |
| text_selection | string | Yes | The exact text on the page to anchor the inline comment to. Must match text that exists in the page content. |
| text_selection_match_count | integer | No | Total number of times the selected text appears on the page. Defaults to 1. |
| text_selection_match_index | integer | No | Zero-based index of which occurrence of the text to anchor to. Defaults to 0 (first occurrence). |
| content_format | string | No | (Optional) Format of body. Options: 'markdown' (default) or 'storage' (raw Confluence storage XML). Use 'storage' to insert macros or elements that markdown cannot express. |

### Get Labels

Get labels for Confluence content (pages, blog posts, or attachments).

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| page_id | string | Yes | Confluence content ID (page, blog post, or attachment). For pages: numeric ID from URL (e.g., '123456789'). For attachments: ID with 'att' prefix (e.g., 'att123456789'). Works with any Confluence content type that supports labels. |

### Add Label

Add label to Confluence content (pages, blog posts, or attachments).

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| page_id | string | Yes | Confluence content ID to label. For pages/blogs: numeric ID (e.g., '123456789'). For attachments: ID with 'att' prefix (e.g., 'att123456789'). Use get\_attachments to find attachment IDs. |
| name | string | Yes | Label name to add (lowercase, no spaces). Examples: 'draft', 'reviewed', 'confidential', 'v1.0'. Labels help organize and categorize content. |

### Get Page Views

Get view statistics for a Confluence page.

Parameters:

## Confluence Comments & Labels (continued 3)

| Parameter | Type | Required | Description |
| - | - | - | - |
| page_id | string | Yes | Confluence page ID (numeric ID, can be found in the page URL). For example, in '[https://example.atlassian.net/wiki/spaces/TEAM/pages/123456789/Page+Title](https://example.atlassian.net/wiki/spaces/TEAM/pages/123456789/Page+Title)', the page ID is '123456789'. |
| include_title | boolean | No | Whether to fetch and include the page title |
| Example: | | | |

```json theme={null}
{"page_id": "12345678", "period": "lastMonth"}
```

> [!TIP]
>
> Useful for identifying popular or stale content. Available periods depend on your Confluence analytics configuration.

> [!WARNING]
>
> Analytics features may require additional permissions on Server/DC.
