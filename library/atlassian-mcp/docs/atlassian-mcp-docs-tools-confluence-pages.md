---
title: "Confluence Pages"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/confluence-pages.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Confluence Pages."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-confluence-pages-2.md
---

# Confluence Pages

> Source: https://mcp-atlassian.soomiles.com/docs/tools/confluence-pages.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Confluence Pages.

> Create, read, update, delete pages, and navigate page trees

### Get Page

Get content of a specific Confluence page by its ID, or by its title and space key.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| page_id | string | No | Confluence page ID, full page URL, or tiny link. For example: '123456789', '[https://example.atlassian.net/wiki/spaces/TEAM/pages/123456789/Page+Title](https://example.atlassian.net/wiki/spaces/TEAM/pages/123456789/Page+Title)', or '[https://example.atlassian.net/wiki/x/N4CIO](https://example.atlassian.net/wiki/x/N4CIO)'. Provide this OR both 'title' and 'space\_key'. If page\_id is provided, title and space\_key will be ignored. |
| title | string | No | The exact title of the Confluence page. Use this with 'space\_key' if 'page\_id' is not known. |
| space_key | string | No | The key of the Confluence space where the page resides (e.g., 'DEV', 'TEAM'). Required if using 'title'. |
| include_metadata | boolean | No | Whether to include page metadata such as creation date, last update, version, and labels. |
| convert_to_markdown | boolean | No | Whether to convert page to markdown (true) or return raw Confluence storage XHTML (false). Storage output preserves macros and task metadata for safe round-tripping, but CAUTION: it significantly increases token usage in AI responses. |
| Example: | | | |

```json theme={null}
{"page_id": "12345678", "include_metadata": true}
```

> [!TIP]
>
> Content is returned in Markdown format by default. Set convert_to_markdown to false to retrieve exact Confluence storage XHTML when macro preservation matters. Use include_metadata for labels, version info, and last modified date. When Confluence supplies version details, the response metadata includes version_author (the author display name) and version_date (the raw ISO 8601 version timestamp).

### Create Page

Create a new Confluence page.

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

## Confluence Pages (continued 1)

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| space_key | string | Yes | The key of the space to create the page in (usually a short uppercase code like 'DEV', 'TEAM', or 'DOC') |
| title | string | Yes | The title of the page |
| content | string | No | The content of the page. Format depends on content\_format parameter. Can be Markdown (default), wiki markup, storage format, or XHTML storage format. Either 'content' or 'content\_file' must be provided, but not both. |
| parent_id | string | No | (Optional) parent page ID. If provided, this page will be created as a child of the specified page |
| content_format | string | No | (Optional) The format of the content parameter. Options: 'markdown' (default), 'wiki', 'storage', or 'xhtml'. Use 'xhtml' when providing Confluence XHTML storage format (same as 'storage'). Wiki format uses Confluence wiki markup syntax |
| enable_heading_anchors | boolean | No | (Optional) Whether to enable automatic heading anchor generation. Only applies when content\_format is 'markdown' |
| include_content | boolean | No | (Optional) Whether to include page content in the response. Defaults to false since callers already have the content at create time |
| emoji | string | No | (Optional) Page title emoji (icon shown in navigation). Can be any emoji character like '📝', '🚀', '📚'. Set to null/None to remove. |
| content_file | string | No | (Optional) Absolute or relative filesystem path to read the page body from (UTF-8). Use this instead of 'content' when the body is too large to pass comfortably as a tool argument. Mutually exclusive with 'content'. |
| page_width | string | No | (Optional) Page layout width. Options: 'full-width', 'default'. Defaults to null (Confluence default). |
| table_layout | string | No | (Optional) Table width preset applied to all markdown tables. Options: 'full-width' (1800 px), 'wide' (960 px), 'default' (760 px). Only applies when content\_format is 'markdown'. |
