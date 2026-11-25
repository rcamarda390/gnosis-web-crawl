---
title: "Confluence Pages: Confluence Pages (continued 6)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/confluence-pages.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Confluence Pages: Confluence Pages (continued 6)."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-confluence-pages.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-confluence-pages-3.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-confluence-pages-5.md
---

# Confluence Pages

> Source: https://mcp-atlassian.soomiles.com/docs/tools/confluence-pages.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Confluence Pages: Confluence Pages (continued 6).

## Confluence Pages (continued 6)

```json theme={null}
{"page_id": "12345678", "heading_text": "Weekly Update", "new_content": "- Shipped v2.1\n- Started v2.2 planning", "version_comment": "Weekly sync"}
```

> [!TIP]
>
> Use this instead of confluence_update_page when the page contains macros, layouts, task lists, or other Confluence-specific elements you don't want to lose. The tool fetches the page as raw storage XML, surgically replaces only the target section, and writes the full XML back — so everything outside the section is preserved exactly.

> [!WARNING]
>
> heading_text must match the heading exactly as it appears in Confluence (case-sensitive, no surrounding emoji — emoji in headings are stripped automatically). If the heading is not found, a ValueError is raised without updating the page.
>
> The section ends at the next same-or-higher heading, including a heading nested in a following excerpt, expand, or layout macro. That wrapper is left intact. Info panels and other macros are not boundaries. Lower-level sibling headings (an h3 after an h2) are still part of the section.

### Move Page

Move a Confluence page to a new parent or space.

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| page_id | string | Yes | ID of the page to move |
| target_parent_id | string | No | Target parent page ID. If omitted with target\_space\_key, moves to space root. |
| target_space_key | string | No | Target space key for cross-space moves |
| position | string | No | Position: 'append' (default, move as child of target), 'above' or 'before' (move before target as sibling), or 'below' or 'after' (move after target as sibling) |
| Example: | | | |

```json theme={null}
{"page_id": "12345678", "target_parent_id": "98765432"}
```

> [!TIP]
>
> Use target_space_key to move pages between spaces. Omit target_parent_id with a space key to move to the space root.

## Confluence Pages (continued 7)

> [!WARNING]
>
> At least one of target_parent_id or target_space_key must be provided.

### Copy Page

Copy a Confluence page to a new location.

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| source_page_id | string | Yes | The ID of the page to copy |
| destination_space_key | string | Yes | Space key for the new page (e.g. 'DEV', 'TEAM') |
| new_title | string | Yes | Title for the new copied page |
| destination_parent_id | string | No | (Optional) Parent page ID in the destination space. When omitted the page is created at the space root. |
| copy_attachments | boolean | No | (Optional) Whether to copy attachments to the new page. Defaults to true. Only supported on Confluence Cloud. |
| Example: | | | |

```json theme={null}
{"source_page_id": "12345678", "destination_space_key": "DOCS", "new_title": "Copied Runbook", "destination_parent_id": "98765432"}
```

### Get Page Restrictions

Get view and edit restrictions for a Confluence page.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| page_id | string | Yes | The ID of the page |

### Set Page Restrictions

Set view and edit restrictions on a Confluence page.

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| page_id | string | Yes | The ID of the page to restrict |
| read_users | array | No | (Optional) Account IDs (Cloud) or usernames (Server/DC) allowed to view the page. Empty list = unrestricted. |
| read_groups | array | No | (Optional) Group names allowed to view the page. |
| edit_users | array | No | (Optional) Account IDs (Cloud) or usernames (Server/DC) allowed to edit the page. |
| edit_groups | array | No | (Optional) Group names allowed to edit the page. |

> [!WARNING]
>
> Omitting all restriction lists or passing empty lists removes all page restrictions.
