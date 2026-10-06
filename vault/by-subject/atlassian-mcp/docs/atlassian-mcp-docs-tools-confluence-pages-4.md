---
title: "Confluence Pages: Confluence Pages (continued 6)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/confluence-pages.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Confluence Pages: Confluence Pages (continued 6)."
relates_to: ["atlassian-mcp-docs-tools-confluence-pages", "atlassian-mcp-docs-tools-confluence-pages-3", "atlassian-mcp-docs-tools-confluence-pages-5"]
---

# Confluence Pages

> Source: https://mcp-atlassian.soomiles.com/docs/tools/confluence-pages.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Confluence Pages: Confluence Pages (continued 6).

## Confluence Pages (continued 6)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `page_id` | `string` | Yes | The ID of the page to update |
| `heading_text` | `string` | Yes | Exact text of the heading that starts the section to replace. Matching is case-sensitive. Use confluence\_get\_page with convert\_to\_markdown=false to inspect exact heading text when unsure. |
| `new_content` | `string` | Yes | Replacement content for the section body. Do NOT include the heading itself — only the body beneath it. Format is controlled by content\_format. |
| `content_format` | `string` | No | (Optional) Format of new\_content. Options: 'markdown' (default) or 'storage' (raw Confluence storage XML). Use 'storage' to insert macros or elements that markdown cannot express. |
| `is_minor_edit` | `boolean` | No | Whether this is a minor edit |
| `version_comment` | `string` | No | Optional comment for this version |
| **Example:** | | | |

```json theme={null}
{"page_id": "12345678", "heading_text": "Weekly Update", "new_content": "- Shipped v2.1\n- Started v2.2 planning", "version_comment": "Weekly sync"}
```

<Tip>
  Use this instead of `confluence_update_page` when the page contains macros, layouts, task lists, or other Confluence-specific elements you don't want to lose. The tool fetches the page as raw storage XML, surgically replaces only the target section, and writes the full XML back — so everything outside the section is preserved exactly.
</Tip>

<Warning>
  `heading_text` must match the heading exactly as it appears in Confluence (case-sensitive, no surrounding emoji — emoji in headings are stripped automatically). If the heading is not found, a `ValueError` is raised without updating the page.
</Warning>

***

### Move Page

Move a Confluence page to a new parent or space.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**

## Confluence Pages (continued 7)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `page_id` | `string` | Yes | ID of the page to move |
| `target_parent_id` | `string` | No | Target parent page ID. If omitted with target\_space\_key, moves to space root. |
| `target_space_key` | `string` | No | Target space key for cross-space moves |
| `position` | `string` | No | Position: 'append' (default, move as child of target), 'above' (move before target as sibling), or 'below' (move after target as sibling) |
| **Example:** | | | |

```json theme={null}
{"page_id": "12345678", "target_parent_id": "98765432"}
```

<Tip>
  Use `target_space_key` to move pages between spaces. Omit `target_parent_id` with a space key to move to the space root.
</Tip>

<Warning>
  At least one of `target_parent_id` or `target_space_key` must be provided.
</Warning>

***

### Copy Page

Copy a Confluence page to a new location.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `source_page_id` | `string` | Yes | The ID of the page to copy |
| `destination_space_key` | `string` | Yes | Space key for the new page (e.g. 'DEV', 'TEAM') |
| `new_title` | `string` | Yes | Title for the new copied page |
| `destination_parent_id` | `string` | No | (Optional) Parent page ID in the destination space. When omitted the page is created at the space root. |
| `copy_attachments` | `boolean` | No | (Optional) Whether to copy attachments to the new page. Defaults to true. Only supported on Confluence Cloud. |
| **Example:** | | | |

```json theme={null}
{"source_page_id": "12345678", "destination_space_key": "DOCS", "new_title": "Copied Runbook", "destination_parent_id": "98765432"}
```

***

### Get Page Restrictions

Get view and edit restrictions for a Confluence page.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `page_id` | `string` | Yes | The ID of the page |

***
