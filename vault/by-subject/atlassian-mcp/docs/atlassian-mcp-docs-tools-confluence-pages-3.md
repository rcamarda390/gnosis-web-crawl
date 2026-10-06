---
title: "Confluence Pages: Confluence Pages (continued 4)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/confluence-pages.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Confluence Pages: Confluence Pages (continued 4)."
relates_to: ["atlassian-mcp-docs-tools-confluence-pages", "atlassian-mcp-docs-tools-confluence-pages-2", "atlassian-mcp-docs-tools-confluence-pages-4"]
---

# Confluence Pages

> Source: https://mcp-atlassian.soomiles.com/docs/tools/confluence-pages.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Confluence Pages: Confluence Pages (continued 4).

## Confluence Pages (continued 4)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `table_layout` | `string` | No | (Optional) Table width preset applied to all markdown tables. Options: 'full-width' (1800 px), 'wide' (960 px), 'default' (760 px). Only applies when content\_format is 'markdown'. |
| **Example:** | | | |

```json theme={null}
{"page_id": "12345678", "title": "Updated Title", "content": "## Updated Content\n\nNew information...", "is_minor_edit": true}
```

<Tip>
  Set `is_minor_edit: true` to skip notification emails. The page version is auto-incremented.
</Tip>

<Note>
  Exactly one of `content` or `content_file` must be provided.
</Note>

***

### Delete Page

Delete an existing Confluence page.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `page_id` | `string` | Yes | The ID of the page to delete |

***

### Get Page Children

Get child pages and folders of a specific Confluence page.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `parent_id` | `string` | Yes | The ID of the parent page whose children you want to retrieve |
| `expand` | `string` | No | Fields to expand in the response (e.g., 'version', 'body.storage'). Defaults to 'version,history'. |
| `limit` | `integer` | No | Maximum number of child items to return (1-50) |
| `include_content` | `boolean` | No | Whether to include the page content in the response |
| `convert_to_markdown` | `boolean` | No | Whether to convert page content to markdown (true) or keep it in raw HTML format (false). Only relevant if include\_content is true. |
| `start` | `integer` | No | Starting index for pagination (0-based) |
| `include_folders` | `boolean` | No | Whether to include child folders in addition to child pages |

***

### Get Space Page Tree

Get page hierarchy for a Confluence space as a flat list.

**Parameters:**

## Confluence Pages (continued 5)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `space_key` | `string` | Yes | Space key |
| `limit` | `integer` | No | Max pages to fetch |

***

### Get Page History

Get a historical version of a specific Confluence page.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `page_id` | `string` | Yes | Confluence page ID (numeric ID, can be found in the page URL). For example, in '[https://example.atlassian.net/wiki/spaces/TEAM/pages/123456789/Page+Title](https://example.atlassian.net/wiki/spaces/TEAM/pages/123456789/Page+Title)', the page ID is '123456789'. |
| `version` | `integer` | Yes | The version number of the page to retrieve |
| `convert_to_markdown` | `boolean` | No | Whether to convert page to markdown (true) or keep it in raw HTML format (false). Raw HTML can reveal macros (like dates) not visible in markdown, but CAUTION: using HTML significantly increases token usage in AI responses. |

***

### Update Page Section

Update a single section of a Confluence page without affecting the rest.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**
