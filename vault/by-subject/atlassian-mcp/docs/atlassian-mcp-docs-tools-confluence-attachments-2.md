---
title: "Confluence Attachments: Confluence Attachments (continued 2)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/confluence-attachments.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Confluence Attachments: Confluence Attachments (continued 2)."
relates_to: ["atlassian-mcp-docs-tools-confluence-attachments"]
---

# Confluence Attachments

> Source: https://mcp-atlassian.soomiles.com/docs/tools/confluence-attachments.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Confluence Attachments: Confluence Attachments (continued 2).

## Confluence Attachments (continued 2)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `content_id` | `string` | Yes | The ID of the Confluence content (page or blog post) to list attachments for. Example: '123456789' |
| `start` | `integer` | No | (Optional) Starting index for pagination. Use 0 for the first page. To get the next page, add the 'limit' value to 'start'. Default: 0 |
| `limit` | `integer` | No | (Optional) Maximum number of attachments to return per request (1-100). Use pagination (start/limit) for large attachment lists. Default: 50 |
| `filename` | `string` | No | (Optional) Filter results to only attachments matching this filename. Exact match only. Example: 'report.pdf' |
| `media_type` | `string` | No | (Optional) Filter by MIME type. **Note**: Confluence API returns 'application/octet-stream' for most binary files (PNG, JPG, PDF) instead of specific MIME types like 'image/png'. For more reliable filtering, use the 'filename' parameter. Examples: 'application/octet-stream' (binary files), 'application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' (for .docx) |
| **Example:** | | | |

```json theme={null}
{"content_id": "12345678", "media_type": "application/octet-stream"}
```

<Tip>
  Use `media_type="application/octet-stream"` for binary files (Confluence returns this for most files including images). Use `filename` parameter for specific files.
</Tip>

<Warning>
  Confluence API returns generic MIME types — use the `mediaTypeDescription` field for human-readable type info.
</Warning>

***

### Download Attachment

Download an attachment from Confluence as an embedded resource.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `attachment_id` | `string` | Yes | The ID of the attachment to download (e.g., 'att123456789'). Find attachment IDs using get\_attachments tool. Example workflow: get\_attachments(content\_id) → use returned ID here. |

## Confluence Attachments (continued 3)

<Note>
  On Confluence Cloud, attachment downloads automatically use the v1 REST endpoint (the legacy `/download/` link was removed and returns 401 for API/scoped tokens). Set `CONFLUENCE_ATTACHMENT_DOWNLOAD_USE_V1` explicitly only to override the automatic Cloud/Server/DC choice.
</Note>

***

### Download All Content Attachments

Download all attachments for a Confluence content item as embedded resources.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `content_id` | `string` | Yes | The ID of the Confluence content (page or blog post) to download attachments from. Example: '123456789' |

***

### Delete Attachment

Permanently delete an attachment from Confluence.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `attachment_id` | `string` | Yes | The ID of the attachment to delete. Attachment IDs can be found using the get\_attachments tool. Example: 'att123456789'. **Warning**: This permanently deletes the attachment and all its versions. |

***

### Get Page Images

Get all images attached to a Confluence page as inline image content.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `content_id` | `string` | Yes | The ID of the Confluence page or blog post to retrieve images from. Example: '123456789' |

<Note>
  On Confluence Cloud, images are fetched via the v1 REST endpoint automatically (the legacy `/download/` link was removed and returns 401 for API/scoped tokens). Override with `CONFLUENCE_ATTACHMENT_DOWNLOAD_USE_V1`.
</Note>

***

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
