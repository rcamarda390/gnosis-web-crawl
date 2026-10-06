---
title: "Confluence Pages: Confluence Pages (continued 2)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/confluence-pages.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Confluence Pages: Confluence Pages (continued 2)."
relates_to: ["atlassian-mcp-docs-tools-confluence-pages", "atlassian-mcp-docs-tools-confluence-pages-3"]
---

# Confluence Pages

> Source: https://mcp-atlassian.soomiles.com/docs/tools/confluence-pages.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Confluence Pages: Confluence Pages (continued 2).

## Confluence Pages (continued 2)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `table_layout` | `string` | No | (Optional) Table width preset applied to all markdown tables. Options: 'full-width' (1800 px), 'wide' (960 px), 'default' (760 px). Only applies when content\_format is 'markdown'. |
| `subtype` | `string` | No | (Optional) Confluence page subtype. Use 'live' to create a Confluence Live Doc. Only supported for Confluence Cloud. |
| **Example:** | | | |

```json theme={null}
{"space_key": "DEV", "title": "Architecture Decision Record", "content": "## Context\n\nWe need to decide...", "parent_id": "98765432", "subtype": "live"}
```

<Tip>
  Use Markdown for content — it's auto-converted to Confluence storage format. Specify `parent_id` to create as a child page. Set `subtype` to `live` on Confluence Cloud to create a Live Doc.
</Tip>

<Note>
  Exactly one of `content` or `content_file` must be provided.
</Note>

***

### Update Page

Update an existing Confluence page.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**

## Confluence Pages (continued 3)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `page_id` | `string` | Yes | The ID of the page to update |
| `title` | `string` | Yes | The new title of the page |
| `content` | `string` | No | The new content of the page. Format depends on content\_format parameter and may be Markdown (default), wiki markup, storage format, or XHTML storage format. Either 'content' or 'content\_file' must be provided, but not both. |
| `is_minor_edit` | `boolean` | No | Whether this is a minor edit |
| `version_comment` | `string` | No | Optional comment for this version |
| `parent_id` | `string` | No | Optional the new parent page ID |
| `content_format` | `string` | No | (Optional) The format of the content parameter. Options: 'markdown' (default), 'wiki', 'storage', or 'xhtml'. Use 'xhtml' when providing Confluence XHTML storage format (same as 'storage'). Wiki format uses Confluence wiki markup syntax |
| `enable_heading_anchors` | `boolean` | No | (Optional) Whether to enable automatic heading anchor generation. Only applies when content\_format is 'markdown' |
| `include_content` | `boolean` | No | (Optional) Whether to include page content in the response. Defaults to false since callers already have the content at update time |
| `emoji` | `string` | No | (Optional) Page title emoji (icon shown in navigation). Can be any emoji character like '📝', '🚀', '📚'. Set to null/None to remove. |
| `content_file` | `string` | No | (Optional) Absolute or relative filesystem path to read the new page body from (UTF-8). Use this instead of 'content' when the body is too large to pass comfortably as a tool argument. Mutually exclusive with 'content'. |
| `page_width` | `string` | No | (Optional) Page layout width. Options: 'full-width', 'default'. Defaults to null (preserve existing). |
