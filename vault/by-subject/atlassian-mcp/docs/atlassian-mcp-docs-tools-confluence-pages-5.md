---
title: "Confluence Pages: Confluence Pages (continued 8)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/confluence-pages.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Confluence Pages: Confluence Pages (continued 8)."
relates_to: ["atlassian-mcp-docs-tools-confluence-pages", "atlassian-mcp-docs-tools-confluence-pages-4"]
---

# Confluence Pages

> Source: https://mcp-atlassian.soomiles.com/docs/tools/confluence-pages.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Confluence Pages: Confluence Pages (continued 8).

## Confluence Pages (continued 8)

### Set Page Restrictions

Set view and edit restrictions on a Confluence page.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `page_id` | `string` | Yes | The ID of the page to restrict |
| `read_users` | `array` | No | (Optional) Account IDs (Cloud) or usernames (Server/DC) allowed to view the page. Empty list = unrestricted. |
| `read_groups` | `array` | No | (Optional) Group names allowed to view the page. |
| `edit_users` | `array` | No | (Optional) Account IDs (Cloud) or usernames (Server/DC) allowed to edit the page. |
| `edit_groups` | `array` | No | (Optional) Group names allowed to edit the page. |

<Warning>
  Omitting all restriction lists or passing empty lists removes all page restrictions.
</Warning>

***

### Get Page Version Diff

Get a unified diff between two versions of a Confluence page.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `page_id` | `string` | Yes | Confluence page ID (numeric ID, can be found in the page URL). For example, in '[https://example.atlassian.net/wiki/spaces/TEAM/pages/123456789/Page+Title](https://example.atlassian.net/wiki/spaces/TEAM/pages/123456789/Page+Title)', the page ID is '123456789'. |
| `from_version` | `integer` | Yes | Source version number |
| `to_version` | `integer` | Yes | Target version number |
| **Example:** | | | |

```json theme={null}
{"page_id": "12345678", "from_version": 1, "to_version": 3}
```

<Tip>
  Use `confluence_get_page_history` to discover available version numbers. The diff is in unified format, showing additions and removals between versions.
</Tip>

***

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
