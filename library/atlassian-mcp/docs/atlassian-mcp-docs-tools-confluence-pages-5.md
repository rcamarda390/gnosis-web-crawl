---
title: "Confluence Pages: Confluence Pages (continued 8)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/confluence-pages.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Confluence Pages: Confluence Pages (continued 8)."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-confluence-pages.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-confluence-pages-4.md
---

# Confluence Pages

> Source: https://mcp-atlassian.soomiles.com/docs/tools/confluence-pages.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Confluence Pages: Confluence Pages (continued 8).

## Confluence Pages (continued 8)

### Get Page Version Diff

Get a unified diff between two versions of a Confluence page.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| page_id | string | Yes | Confluence page ID (numeric ID, can be found in the page URL). For example, in '[https://example.atlassian.net/wiki/spaces/TEAM/pages/123456789/Page+Title](https://example.atlassian.net/wiki/spaces/TEAM/pages/123456789/Page+Title)', the page ID is '123456789'. |
| from_version | integer | Yes | Source version number |
| to_version | integer | Yes | Target version number |
| Example: | | | |

```json theme={null}
{"page_id": "12345678", "from_version": 1, "to_version": 3}
```

> [!TIP]
>
> Use confluence_get_page_history to discover available version numbers. The diff is in unified format, showing additions and removals between versions.
